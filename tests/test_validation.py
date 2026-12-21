"""Validation contract for invoke requests, envelopes and command payloads."""

from __future__ import annotations

import math
import unittest
from enum import Enum
from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field, ValidationError
from pydantic.types import JsonValue

from funcinvoke.command_registry import (
    CommandEnvelope,
    CommandErrorCode,
    CommandRegistry,
    InvokeRequest,
    InvokeResponse,
)


class Role(str, Enum):
    USER = "user"
    ADMIN = "admin"


class User(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    age: Annotated[int, Field(ge=0)]
    role: Role = Role.USER


def request(cmd: str, payload: JsonValue = None) -> InvokeRequest:
    return InvokeRequest(cmd=cmd, callback=0, error=1, payload=payload)


class TestInvokeRequest(unittest.TestCase):
    def test_minimal_request_has_optional_defaults(self) -> None:
        value = InvokeRequest(cmd="ping", callback=0, error=1)
        self.assertIsNone(value.payload)
        self.assertIsNone(value.options)

    def test_validate_mapping_and_existing_model(self) -> None:
        value = InvokeRequest.from_any({"cmd": "ping", "callback": 0, "error": 1})
        self.assertIsInstance(value, InvokeRequest)
        self.assertIs(InvokeRequest.from_any(value), value)

    def test_callback_and_error_ids_accept_uint32_boundaries(self) -> None:
        for value in (0, 0xFFFF_FFFF):
            with self.subTest(value=value):
                req = InvokeRequest(cmd="ping", callback=value, error=value)
                self.assertEqual(req.callback, value)
                self.assertEqual(req.error, value)

    def test_callback_and_error_ids_reject_invalid_values(self) -> None:
        for field in ("callback", "error"):
            for value in (-1, 0x1_0000_0000, True, False, 1.0, "1", None):
                with self.subTest(field=field, value=value):
                    data: dict[str, Any] = {"cmd": "ping", "callback": 0, "error": 1}
                    data[field] = value
                    with self.assertRaises(ValidationError):
                        InvokeRequest.model_validate(data)

    def test_required_fields_and_command_type(self) -> None:
        for field in ("cmd", "callback", "error"):
            with self.subTest(field=field):
                data = {"cmd": "ping", "callback": 0, "error": 1}
                del data[field]
                with self.assertRaises(ValidationError):
                    InvokeRequest.model_validate(data)

        for value in (1, True, None, [], b"ping"):
            with self.subTest(value=value), self.assertRaises(ValidationError):
                InvokeRequest.from_any({"cmd": value, "callback": 0, "error": 1})

    def test_payload_and_options_accept_nested_json(self) -> None:
        payload: JsonValue = {"items": [None, True, False, 0, 1.5, "Grüße", {"x": []}]}
        options: JsonValue = {"headers": {"key": "value"}, "retry": False}

        req = InvokeRequest(cmd="ping", callback=0, error=1, payload=payload, options=options)
        self.assertEqual(req.payload, payload)
        self.assertEqual(req.options, options)

    def test_non_json_values_are_rejected(self) -> None:
        invalid: list[Any] = [b"raw", {1: "not a string key"}, (1, 2), {1, 2}, object()]
        for field in ("payload", "options"):
            for value in invalid:
                with self.subTest(field=field, value=value):
                    data: dict[str, Any] = {"cmd": "ping", "callback": 0, "error": 1}
                    data[field] = value
                    with self.assertRaises(ValidationError):
                        InvokeRequest.model_validate(data)

    def test_unknown_request_fields_are_ignored(self) -> None:
        req = InvokeRequest.from_any({"cmd": "ping", "callback": 0, "error": 1, "extra": 7})
        self.assertNotIn("extra", req.model_dump())

    @unittest.expectedFailure
    def test_nonfinite_numbers_are_not_valid_json_payloads(self) -> None:
        """Known gap: JsonValue currently allows NaN and infinity."""
        for value in (math.nan, math.inf, -math.inf):
            with self.assertRaises(ValidationError):
                InvokeRequest(cmd="ping", callback=0, error=1, payload={"value": value})


class TestCommandEnvelope(unittest.TestCase):
    def test_nested_request_is_validated(self) -> None:
        envelope = CommandEnvelope.model_validate(
            {
                "cmd": "ping",
                "window_label": "main",
                "webview_label": "webview",
                "request": {"cmd": "ping", "callback": 0, "error": 1},
            }
        )
        self.assertIsInstance(envelope.request, InvokeRequest)
        self.assertEqual(envelope.window_label, "main")
        self.assertEqual(envelope.request.cmd, "ping")

    def test_empty_labels_are_rejected(self) -> None:
        for name in ("window_label", "webview_label"):
            with self.subTest(field=name), self.assertRaises(ValidationError):
                data: dict[str, Any] = {
                    "cmd": "ping",
                    "window_label": "main",
                    "webview_label": "view",
                    "request": {"cmd": "ping", "callback": 0, "error": 1},
                }
                data[name] = ""
                CommandEnvelope.model_validate(data)

    def test_extra_envelope_fields_are_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            CommandEnvelope.model_validate(
                {
                    "cmd": "ping",
                    "window_label": "main",
                    "webview_label": "view",
                    "request": {"cmd": "ping", "callback": 0, "error": 1},
                    "extra": "invalid",
                }
            )

    def test_invalid_nested_request_is_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            CommandEnvelope.model_validate(
                {
                    "cmd": "ping",
                    "window_label": "main",
                    "webview_label": "view",
                    "request": {"cmd": "ping", "callback": -1, "error": 1},
                }
            )


class TestCommandPayloadValidation(unittest.IsolatedAsyncioTestCase):
    def assert_validation_error(self, result: InvokeResponse) -> list[JsonValue]:
        self.assertFalse(result.ok)
        data = result.data
        if not isinstance(data, dict):
            self.fail(f"Expected structured error, got {data!r}")
        self.assertEqual(data.get("code"), CommandErrorCode.VALIDATION_ERROR.value)
        details = data.get("details")
        if not isinstance(details, list):
            self.fail(f"Expected error list, got {details!r}")
        return details

    async def test_untyped_command_parameter_accepts_any_json(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def echo(value: Any) -> Any:
            return value

        for value in (None, True, 42, "hello", [], {"a": 1}):
            with self.subTest(value=value):
                result = await registry.dispatch(request("echo", {"value": value}))  # type: ignore
                self.assertTrue(result.ok)
                self.assertEqual(result.data, value)

    async def test_missing_parameter_is_required_even_if_nullable(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def nullable(value: str | None) -> str | None:
            return value

        self.assert_validation_error(await registry.dispatch(request("nullable", {})))
        result = await registry.dispatch(request("nullable", {"value": None}))
        self.assertTrue(result.ok)
        self.assertIsNone(result.data)

    async def test_nullable_parameter_with_default_is_optional(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def nullable(value: str | None = None) -> str | None:
            return value

        result = await registry.dispatch(request("nullable"))
        self.assertTrue(result.ok)
        self.assertIsNone(result.data)

    async def test_regular_parameter_defaults_are_used(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def defaults(count: int = 2, active: bool = True) -> dict[str, JsonValue]:
            return {"count": count, "active": active}

        result = await registry.dispatch(request("defaults", {}))
        self.assertTrue(result.ok)
        self.assertEqual(result.data, {"count": 2, "active": True})

    async def test_annotated_constraints_remain_effective_with_camel_case(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def count(item_count: Annotated[int, Field(ge=1, le=5)]) -> int:
            return item_count

        for alias in ("itemCount", "item_count"):
            with self.subTest(alias=alias):
                good = await registry.dispatch(request("count", {alias: 5}))
                self.assertTrue(good.ok)
                self.assertEqual(good.data, 5)
                for invalid in (0, 6):
                    self.assert_validation_error(
                        await registry.dispatch(request("count", {alias: invalid}))
                    )

    async def test_both_aliases_cannot_be_submitted_for_same_argument(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def hello(user_name: str) -> str:
            return user_name

        result = await registry.dispatch(
            request("hello", {"userName": "Ada", "user_name": "other"})
        )
        self.assert_validation_error(result)

    async def test_pydantic_model_is_injected_as_validated_instance(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def user_info(user: User) -> dict[str, JsonValue]:
            return {
                "is_model": isinstance(user, User),
                "name": user.name,
                "age": user.age,
                "role": user.role.value,
            }

        result = await registry.dispatch(
            request("user_info", {"user": {"name": "Ada", "age": 30, "role": "admin"}})
        )
        self.assertTrue(result.ok)
        self.assertEqual(result.data, {"is_model": True, "name": "Ada", "age": 30, "role": "admin"})

    async def test_nested_model_rejects_bad_fields_and_unknown_enum(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def user_info(user: User) -> str:
            return user.name

        samples: list[dict[str, JsonValue]] = [
            {"name": "Ada", "age": -1},
            {"name": "Ada", "age": 30, "role": "unknown"},
            {"name": "Ada", "age": 30, "extra": True},
            {"name": "Ada"},
        ]
        for data in samples:
            with self.subTest(data=data):
                self.assert_validation_error(
                    await registry.dispatch(request("user_info", {"user": data}))
                )

    async def test_typed_list_items_are_validated(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def total(values: list[int]) -> int:
            return sum(values)

        result = await registry.dispatch(request("total", {"values": [1, 2, 3]}))
        self.assertTrue(result.ok)
        self.assertEqual(result.data, 6)
        self.assert_validation_error(
            await registry.dispatch(request("total", {"values": [1, "invalid"]}))
        )

    async def test_invalid_payload_does_not_execute_handler(self) -> None:
        registry = CommandRegistry()
        calls: list[int] = []

        @registry.command()
        def strict(value: Annotated[int, Field(strict=True)]) -> int:
            calls.append(value)
            return value

        for invalid in ("1", True, 1.5):
            self.assert_validation_error(
                await registry.dispatch(request("strict", {"value": invalid}))
            )
        self.assertEqual(calls, [])
        self.assertTrue((await registry.dispatch(request("strict", {"value": 1}))).ok)
        self.assertEqual(calls, [1])

    async def test_error_details_include_locations_but_not_raw_input(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def count(value: int) -> int:
            return value

        response = await registry.dispatch(request("count", {"value": "private-value"}))
        details = self.assert_validation_error(response)
        self.assertTrue(details)
        for detail in details:
            if not isinstance(detail, dict):
                self.fail(f"Expected validation error object, got {detail!r}")
            self.assertIn("loc", detail)
            self.assertIn("type", detail)
            self.assertNotIn("input", detail)
            self.assertNotIn("url", detail)
        self.assertNotIn("private-value", repr(details))


if __name__ == "__main__":
    unittest.main()
