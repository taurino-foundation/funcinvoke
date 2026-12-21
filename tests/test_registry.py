"""Registry contract tests, runnable with pytest or unittest on Python 3.10+."""

from __future__ import annotations

import asyncio
import threading
import unittest
from dataclasses import dataclass
from typing import Annotated, Any, cast

import msgpack
from pydantic import Field, ValidationError
from pydantic.types import JsonValue

from funcinvoke.command_registry import (
    CommandErrorCode,
    CommandException,
    CommandRegistry,
    DependencyContainer,
    Depends,
    InvokeRequest,
    InvokeResponse,
)


@dataclass
class AppContext:
    name: str = "application"


@dataclass
class Service:
    value: str = "dependency"


def request(cmd: str, payload: JsonValue = None) -> InvokeRequest:
    """Create a valid invoke request without requiring an IPC transport."""
    return InvokeRequest(cmd=cmd, callback=1, error=2, payload=payload)


class RegistryTestCase(unittest.IsolatedAsyncioTestCase):
    def assert_error(
        self,
        response: InvokeResponse,
        code: CommandErrorCode,
    ) -> dict[str, JsonValue]:
        self.assertFalse(response.ok)
        data = response.data
        if not isinstance(data, dict):
            self.fail(f"Expected a structured error response, got {data!r}")
        self.assertEqual(data.get("code"), code.value)
        self.assertIsInstance(data.get("message"), str)
        return data


class TestRegistration(RegistryTestCase):
    def test_decorator_registration_and_custom_name(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def hello() -> str:
            return "hello"

        @registry.command("custom")
        def other() -> str:
            return "other"

        self.assertEqual(hello(), "hello")
        self.assertEqual(other(), "other")
        self.assertEqual(registry.list_commands(), ["custom", "hello"])
        self.assertTrue(registry.is_registered("hello"))
        self.assertFalse(registry.is_registered("other"))
        self.assertEqual(registry.registered_keys(), {"hello", "custom"})

        # A caller cannot modify the registry through the returned set.
        registry.registered_keys().clear()
        self.assertTrue(registry.is_registered("hello"))

    def test_invalid_and_duplicate_names(self) -> None:
        registry = CommandRegistry()

        def handler() -> str:
            return "ok"

        for invalid in ("", " ", "taurino.internal"):
            with self.subTest(name=invalid), self.assertRaises(ValueError):
                registry.register(invalid, handler)

        self.assertEqual(registry.list_commands(), [])
        registry.register("handler", handler)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            registry.register("handler", handler)

        self.assertEqual(registry.list_commands(), ["handler"])

    def test_invalid_handler_signatures_do_not_register(self) -> None:
        registry = CommandRegistry()

        def positional_only(value: int, /) -> int:
            return value

        def variadic(*values: int) -> int:
            return sum(values)

        def keywords(**values: int) -> int:
            return sum(values.values())

        for func in (positional_only, variadic, keywords):
            with self.subTest(func=func.__name__), self.assertRaises(TypeError):
                registry.register(func.__name__, func)

        self.assertEqual(registry.list_commands(), [])

    def test_describe_distinguishes_payload_and_injection(self) -> None:
        registry = CommandRegistry(context_type=AppContext)

        @registry.command()
        async def hello(
            app: AppContext,
            service: Annotated[Service, Depends()],
            user_name: str,
        ) -> str:
            return f"{app.name}:{service.value}:{user_name}"

        info = registry.describe()["hello"]
        self.assertEqual(info["params"], ["user_name"])
        self.assertEqual(info["injected"], ["app", "service"])
        self.assertTrue(info["async"])


class TestDispatch(RegistryTestCase):
    async def test_sync_handler_runs_outside_event_loop_thread(self) -> None:
        registry = CommandRegistry()
        event_loop_thread = threading.get_ident()

        @registry.command()
        def add(a: int, b: int = 2) -> dict[str, int]:
            return {"sum": a + b, "thread": threading.get_ident()}

        response = await registry.dispatch(request("add", {"a": 3}))
        self.assertTrue(response.ok)
        data = response.data
        if not isinstance(data, dict):
            self.fail(f"Unexpected result: {data!r}")
        self.assertEqual(data["sum"], 5)
        self.assertNotEqual(data["thread"], event_loop_thread)

    async def test_async_handler_and_mapping_request(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        async def hello(user_name: str) -> str:
            await asyncio.sleep(0)
            return f"Hello {user_name}"

        response = await registry.dispatch(
            {
                "cmd": "hello",
                "callback": 10,
                "error": 11,
                "payload": {"userName": "Ada"},
            }
        )
        self.assertTrue(response.ok)
        self.assertEqual(response.data, "Hello Ada")

    async def test_sync_handler_returning_awaitable(self) -> None:
        registry = CommandRegistry()

        async def value() -> int:
            await asyncio.sleep(0)
            return 42

        @registry.command()
        def handler() -> Any:
            return value()

        response = await registry.dispatch(request("handler"))
        self.assertTrue(response.ok)
        self.assertEqual(response.data, 42)

    async def test_missing_command(self) -> None:
        response = await CommandRegistry().dispatch(request("missing"))
        self.assert_error(response, CommandErrorCode.NO_HANDLER)

    async def test_no_argument_commands_reject_unexpected_payload(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def ping() -> str:
            return "pong"

        for payload in (None, {}):
            with self.subTest(payload=payload):
                self.assertEqual(
                    (await registry.dispatch(request("ping", payload))).data,
                    "pong",
                )

        response = await registry.dispatch(request("ping", {"extra": True}))
        self.assert_error(response, CommandErrorCode.INVALID_PARAMS)

    async def test_invalid_payload_shapes(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> str:
            return "ok"

        for payload in ([], 1, True, "text"):
            with self.subTest(payload=payload):
                response = await registry.dispatch(request("handler", payload))
                self.assert_error(response, CommandErrorCode.INVALID_PARAMS)

    async def test_invalid_envelope_raises_validation_error(self) -> None:
        registry = CommandRegistry()
        for invalid in (-1, 2**32, True, "1"):
            with self.subTest(callback=invalid), self.assertRaises(ValidationError):
                await registry.dispatch({"cmd": "ping", "callback": invalid, "error": 1})


class TestValidation(RegistryTestCase):
    async def test_aliases_defaults_and_annotated_constraints(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def repeat(
            user_name: str,
            count: Annotated[int, Field(ge=1, le=3)] = 1,
        ) -> list[str]:
            return [user_name] * count

        for alias in ("user_name", "userName"):
            with self.subTest(alias=alias):
                response = await registry.dispatch(request("repeat", {alias: "Ada"}))
                self.assertTrue(response.ok)
                self.assertEqual(response.data, ["Ada"])

        good = await registry.dispatch(request("repeat", {"userName": "Ada", "count": 3}))
        self.assertEqual(good.data, ["Ada"] * 3)

        invalid: list[dict[str, JsonValue]] = [
            {},
            {"userName": "Ada", "count": 0},
            {"userName": "Ada", "count": 4},
            {"userName": "Ada", "count": "invalid"},
            {"userName": "Ada", "extra": 1},
            {"userName": "Ada", "user_name": "Ada"},
        ]
        for payload in invalid:
            with self.subTest(payload=payload):
                response = await registry.dispatch(request("repeat", payload))
                error = self.assert_error(response, CommandErrorCode.VALIDATION_ERROR)
                self.assertIsInstance(error["details"], list)

    async def test_validation_errors_do_not_expose_raw_input(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def count(value: int) -> int:
            return value

        response = await registry.dispatch(request("count", {"value": "private-value"}))
        details = self.assert_error(response, CommandErrorCode.VALIDATION_ERROR)["details"]
        self.assertNotIn("private-value", repr(details))


class TestContext(RegistryTestCase):
    async def test_context_is_explicitly_configured_and_bound_later(self) -> None:
        registry = CommandRegistry[AppContext](context_type=AppContext)

        @registry.command()
        def greet(app: AppContext, user: str) -> str:
            return f"{app.name}:{user}"

        self.assertIs(registry.context_type, AppContext)
        self.assertFalse(registry.context_bound)
        missing = await registry.dispatch(request("greet", {"user": "Ada"}))
        self.assert_error(missing, CommandErrorCode.INTERNAL_ERROR)

        registry.bind(AppContext("main"))
        self.assertTrue(registry.context_bound)
        response = await registry.dispatch(request("greet", {"user": "Ada"}))
        self.assertTrue(response.ok)
        self.assertEqual(response.data, "main:Ada")

    async def test_dynamic_context_inference(self) -> None:
        registry = CommandRegistry[Any]()
        self.assertIsNone(registry.context_type)
        registry.bind(AppContext("dynamic"))

        @registry.command()
        def context_name(app: AppContext) -> str:
            return app.name

        self.assertIs(registry.context_type, AppContext)
        response = await registry.dispatch(request("context_name"))
        self.assertEqual(response.data, "dynamic")

    async def test_none_is_an_actual_bound_context(self) -> None:
        registry = CommandRegistry[None](context_type=type(None))

        @registry.command()
        def is_none(context: None) -> bool:
            return context is None

        self.assertFalse(registry.context_bound)
        self.assert_error(
            await registry.dispatch(request("is_none")),
            CommandErrorCode.INTERNAL_ERROR,
        )
        registry.bind(None)
        self.assertTrue(registry.context_bound)
        self.assertEqual((await registry.dispatch(request("is_none"))).data, True)

        with self.assertRaisesRegex(RuntimeError, "already bound"):
            registry.bind(None)

    def test_wrong_context_type_and_double_binding(self) -> None:
        registry = CommandRegistry[AppContext](context_type=AppContext)
        with self.assertRaises(TypeError):
            registry.bind(cast(Any, Service()))
        self.assertFalse(registry.context_bound)
        registry.bind(AppContext())
        with self.assertRaisesRegex(RuntimeError, "already bound"):
            registry.bind(AppContext())

    def test_dynamic_context_cannot_be_inferred_after_registration(self) -> None:
        registry = CommandRegistry[Any]()

        @registry.command()
        def ping() -> str:
            return "pong"

        with self.assertRaisesRegex(RuntimeError, "Cannot infer context type"):
            registry.bind(AppContext())
        self.assertIsNone(registry.context_type)

    async def test_context_cannot_be_supplied_or_overridden_by_client(self) -> None:
        registry = CommandRegistry(context_type=AppContext)
        registry.bind(AppContext("trusted"))
        calls: list[str] = []

        @registry.command()
        def greet(app: AppContext, user: str) -> str:
            calls.append(app.name)
            return f"{app.name}:{user}"

        response = await registry.dispatch(
            request("greet", {"user": "Ada", "app": {"name": "untrusted"}})
        )
        self.assert_error(response, CommandErrorCode.VALIDATION_ERROR)
        self.assertEqual(calls, [])
        valid = await registry.dispatch(request("greet", {"user": "Ada"}))
        self.assertEqual(valid.data, "trusted:Ada")
        self.assertEqual(calls, ["trusted"])

    def test_injected_parameter_may_not_have_a_default(self) -> None:
        registry = CommandRegistry(context_type=AppContext)

        def wrong(app: AppContext = AppContext()) -> str:  # noqa: B008
            return app.name

        with self.assertRaisesRegex(TypeError, "cannot have a default"):
            registry.register("wrong", wrong)

        self.assertFalse(registry.is_registered("wrong"))


class TestDependencyInjection(RegistryTestCase):
    async def test_singleton_and_context_are_injected_together(self) -> None:
        container = DependencyContainer()
        container.register_singleton(Service, Service("shared"))
        registry = CommandRegistry(context_type=AppContext, container=container)
        registry.bind(AppContext("app"))

        @registry.command()
        async def handler(app: AppContext, service: Annotated[Service, Depends()]) -> str:
            return f"{app.name}:{service.value}"

        response = await registry.dispatch(request("handler"))
        self.assertEqual(response.data, "app:shared")

    async def test_concurrent_async_factory_is_called_only_once(self) -> None:
        container = DependencyContainer()
        registry = CommandRegistry(container=container)
        calls = 0

        async def factory() -> Service:
            nonlocal calls
            calls += 1
            await asyncio.sleep(0.01)
            return Service("cached")

        container.register_factory(Service, factory)

        @registry.command()
        async def handler(service: Annotated[Service, Depends()]) -> str:
            return service.value

        responses = await asyncio.gather(*(registry.dispatch(request("handler")) for _ in range(8)))
        self.assertEqual(calls, 1)
        self.assertTrue(all(response.ok for response in responses))
        self.assertEqual([response.data for response in responses], ["cached"] * 8)

    async def test_missing_dependency(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler(service: Annotated[Service, Depends()]) -> str:
            return service.value

        self.assert_error(
            await registry.dispatch(request("handler")),
            CommandErrorCode.DEPENDENCY_ERROR,
        )

    async def test_client_cannot_inject_a_service(self) -> None:
        registry = CommandRegistry()
        registry.container.register_singleton(Service, Service("trusted"))

        @registry.command()
        def handler(service: Annotated[Service, Depends()], user: str) -> str:
            return f"{service.value}:{user}"

        response = await registry.dispatch(
            request("handler", {"user": "Ada", "service": {"value": "untrusted"}})
        )
        self.assert_error(response, CommandErrorCode.VALIDATION_ERROR)


class TestHooksAndErrors(RegistryTestCase):
    async def test_hook_order_and_arguments(self) -> None:
        registry = CommandRegistry()
        events: list[tuple[str, Any]] = []

        @registry.before
        async def before(name: str, payload: dict[str, Any]) -> None:
            events.append(("before", (name, dict(payload))))

        @registry.command()
        def hello(name: str) -> str:
            events.append(("handler", name))
            return f"Hello {name}"

        @registry.after
        def after(name: str, payload: dict[str, Any], response: dict[str, Any]) -> None:
            events.append(("after", (name, dict(payload), dict(response))))

        result = await registry.dispatch(request("hello", {"name": "Ada"}))
        self.assertTrue(result.ok)
        self.assertEqual(
            events,
            [
                ("before", ("hello", {"name": "Ada"})),
                ("handler", "Ada"),
                ("after", ("hello", {"name": "Ada"}, {"ok": True, "data": "Hello Ada"})),
            ],
        )

    async def test_after_hook_failure_does_not_replace_response(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def ping() -> str:
            return "pong"

        @registry.after
        def failing_hook(name: str, payload: dict[str, Any], response: dict[str, Any]) -> None:
            raise RuntimeError("hook failure")

        with self.assertLogs("funcinvoke.command_registry", level="ERROR"):
            result = await registry.dispatch(request("ping"))
        self.assertTrue(result.ok)
        self.assertEqual(result.data, "pong")

    async def test_command_exception_preserves_public_details(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> None:
            raise CommandException(
                CommandErrorCode.INVALID_PARAMS,
                "Invalid operation",
                {"reason": "not permitted"},
            )

        response = await registry.dispatch(request("handler"))
        data = self.assert_error(response, CommandErrorCode.INVALID_PARAMS)
        self.assertEqual(data["message"], "Invalid operation")
        self.assertEqual(data["details"], {"reason": "not permitted"})

    async def test_unexpected_error_is_redacted_unless_debug_enabled(self) -> None:
        for debug in (False, True):
            with self.subTest(debug=debug):
                registry = CommandRegistry(debug=debug)

                @registry.command()
                def handler() -> None:
                    raise RuntimeError("private diagnostic")

                with self.assertLogs("funcinvoke.command_registry", level="ERROR"):
                    response = await registry.dispatch(request("handler"))
                data = self.assert_error(response, CommandErrorCode.EXECUTION_ERROR)
                self.assertEqual(data["details"], "private diagnostic" if debug else None)


class TestSerializationAndLifecycle(RegistryTestCase):
    async def test_dataclass_response_and_messagepack_roundtrip(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> Service:
            return Service("serialized")

        response = await registry.dispatch(request("handler"))
        self.assertTrue(response.ok)
        self.assertEqual(response.data, {"value": "serialized"})
        self.assertEqual(
            msgpack.unpackb(response.to_bytes(), raw=False),
            {"ok": True, "data": {"value": "serialized"}},
        )

    async def test_close_clears_handlers_context_hooks_and_dependencies(self) -> None:
        registry = CommandRegistry(context_type=AppContext)
        registry.bind(AppContext())
        registry.container.register_singleton(Service, Service())
        events: list[str] = []

        @registry.after
        def after(name: str, payload: dict[str, Any], response: dict[str, Any]) -> None:
            events.append(name)

        @registry.command()
        def ping() -> str:
            return "pong"

        self.assertTrue((await registry.dispatch(request("ping"))).ok)
        self.assertEqual(events, ["ping"])
        registry.close()

        self.assertEqual(registry.registered_keys(), set())
        self.assertFalse(registry.context_bound)
        self.assertIs(registry.context_type, AppContext)
        with self.assertRaises(CommandException):
            await registry.container.resolve(Service)

        self.assert_error(await registry.dispatch(request("ping")), CommandErrorCode.NO_HANDLER)
        self.assertEqual(events, ["ping"])
        registry.bind(AppContext("reused"))

    def test_close_resets_inferred_context_type(self) -> None:
        registry = CommandRegistry[Any]()
        registry.bind(AppContext())
        registry.close()
        self.assertIsNone(registry.context_type)
        registry.bind(Service())
        self.assertIs(registry.context_type, Service)


if __name__ == "__main__":
    unittest.main()
