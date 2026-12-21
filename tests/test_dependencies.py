"""Unit tests for DependencyContainer, independent of command dispatch.

Run with pytest (recommended for the project) or the standard-library unittest.
The tests deliberately use the public API rather than private cache state.
"""

from __future__ import annotations

import asyncio
import unittest
from dataclasses import dataclass
from typing import Any, cast

from funcinvoke.command_registry import (
    CommandErrorCode,
    CommandException,
    DependencyContainer,
)


@dataclass
class Service:
    name: str = "service"


@dataclass
class SpecialService(Service):
    pass


@dataclass
class OtherService:
    name: str = "other"


class DependencyTestCase(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.container = DependencyContainer()

    async def assert_missing(self, dep_type: type[Any]) -> None:
        with self.assertRaises(CommandException) as raised:
            await self.container.resolve(dep_type)

        self.assertEqual(raised.exception.code, CommandErrorCode.DEPENDENCY_ERROR)
        self.assertIn(dep_type.__name__, raised.exception.message)


class TestSingletons(DependencyTestCase):
    async def test_resolve_returns_exact_registered_instance(self) -> None:
        service = Service("original")
        self.container.register_singleton(Service, service)

        self.assertIs(await self.container.resolve(Service), service)
        self.assertIs(await self.container.resolve(Service), service)

    async def test_subclass_can_be_registered_for_base_type(self) -> None:
        instance = SpecialService("special")
        self.container.register_singleton(Service, instance)

        self.assertIs(await self.container.resolve(Service), instance)
        # Registration is keyed by the declared type, not every base/subclass.
        await self.assert_missing(SpecialService)

    async def test_dependencies_are_resolved_by_exact_registration_key(self) -> None:
        base = Service()
        special = SpecialService()
        self.container.register_singleton(Service, base)
        self.container.register_singleton(SpecialService, special)

        self.assertIs(await self.container.resolve(Service), base)
        self.assertIs(await self.container.resolve(SpecialService), special)

    async def test_wrong_singleton_type_is_rejected(self) -> None:
        with self.assertRaisesRegex(TypeError, "Expected instance of Service"):
            self.container.register_singleton(Service, cast(Any, OtherService()))

        await self.assert_missing(Service)

    async def test_rejected_registration_does_not_replace_valid_singleton(self) -> None:
        original = Service()
        self.container.register_singleton(Service, original)

        with self.assertRaises(TypeError):
            self.container.register_singleton(Service, cast(Any, OtherService()))

        self.assertIs(await self.container.resolve(Service), original)

    async def test_registering_same_type_replaces_singleton(self) -> None:
        first = Service("first")
        second = Service("second")

        self.container.register_singleton(Service, first)
        self.assertIs(await self.container.resolve(Service), first)
        self.container.register_singleton(Service, second)
        self.assertIs(await self.container.resolve(Service), second)

    async def test_falsey_singletons_are_not_treated_as_missing(self) -> None:
        self.container.register_singleton(bool, False)
        self.container.register_singleton(int, 0)
        self.container.register_singleton(str, "")

        self.assertIs(await self.container.resolve(bool), False)
        self.assertEqual(await self.container.resolve(int), 0)
        self.assertEqual(await self.container.resolve(str), "")

    @unittest.expectedFailure
    async def test_none_singleton_is_distinct_from_missing_registration(self) -> None:
        """Known bug: resolve() checks a cached value against None.

        Once resolve() checks key membership instead, remove expectedFailure.
        """
        self.container.register_singleton(type(None), None)
        self.assertIsNone(await self.container.resolve(type(None)))


class TestFactories(DependencyTestCase):
    async def test_sync_factory_is_lazy_and_caches_its_result(self) -> None:
        calls = 0

        def factory() -> Service:
            nonlocal calls
            calls += 1
            return Service("factory")

        self.container.register_factory(Service, factory)
        self.assertEqual(calls, 0)

        first = await self.container.resolve(Service)
        second = await self.container.resolve(Service)
        self.assertIs(first, second)
        self.assertEqual(first.name, "factory")
        self.assertEqual(calls, 1)

    async def test_async_factory_is_awaited_and_cached(self) -> None:
        calls = 0

        async def factory() -> Service:
            nonlocal calls
            calls += 1
            await asyncio.sleep(0)
            return Service("async")

        self.container.register_factory(Service, factory)
        first = await self.container.resolve(Service)
        second = await self.container.resolve(Service)
        self.assertIs(first, second)
        self.assertEqual(first.name, "async")
        self.assertEqual(calls, 1)

    async def test_sync_factory_can_return_an_awaitable(self) -> None:
        async def create() -> Service:
            return Service("awaitable")

        self.container.register_factory(Service, create)
        resolved = await self.container.resolve(Service)
        self.assertEqual(resolved.name, "awaitable")

    async def test_factory_can_return_a_subclass(self) -> None:
        service = SpecialService()
        self.container.register_factory(Service, lambda: service)
        self.assertIs(await self.container.resolve(Service), service)

    async def test_registering_factory_invalidates_existing_singleton(self) -> None:
        old = Service("old")
        new = Service("new")
        self.container.register_singleton(Service, old)
        self.container.register_factory(Service, lambda: new)
        self.assertIs(await self.container.resolve(Service), new)

    async def test_registering_factory_invalidates_cached_factory_result(self) -> None:
        old = Service("old")
        new = Service("new")
        self.container.register_factory(Service, lambda: old)
        self.assertIs(await self.container.resolve(Service), old)

        self.container.register_factory(Service, lambda: new)
        self.assertIs(await self.container.resolve(Service), new)

    async def test_registering_singleton_overrides_factory(self) -> None:
        calls = 0

        def factory() -> Service:
            nonlocal calls
            calls += 1
            return Service("factory")

        explicit = Service("explicit")
        self.container.register_factory(Service, factory)
        self.container.register_singleton(Service, explicit)
        self.assertIs(await self.container.resolve(Service), explicit)
        self.assertEqual(calls, 0)

    async def test_none_factory_result_is_cached(self) -> None:
        calls = 0

        def factory() -> None:
            nonlocal calls
            calls += 1
            return None

        self.container.register_factory(type(None), factory)
        self.assertIsNone(await self.container.resolve(type(None)))
        self.assertIsNone(await self.container.resolve(type(None)))
        self.assertEqual(calls, 1)


class TestDependencyErrors(DependencyTestCase):
    async def test_unregistered_type_raises_dependency_error(self) -> None:
        await self.assert_missing(Service)

    async def test_sync_factory_wrong_type_raises_dependency_error(self) -> None:
        self.container.register_factory(Service, lambda: cast(Any, OtherService()))

        with self.assertRaises(CommandException) as raised:
            await self.container.resolve(Service)

        self.assertEqual(raised.exception.code, CommandErrorCode.DEPENDENCY_ERROR)
        self.assertIn("wrong type", raised.exception.message)

    async def test_async_factory_wrong_type_raises_dependency_error(self) -> None:
        async def invalid() -> Service:
            return cast(Any, OtherService())

        self.container.register_factory(Service, invalid)

        with self.assertRaises(CommandException) as raised:
            await self.container.resolve(Service)

        self.assertEqual(raised.exception.code, CommandErrorCode.DEPENDENCY_ERROR)
        self.assertIn("wrong type", raised.exception.message)

    async def test_failed_type_validation_is_not_cached(self) -> None:
        attempts = 0
        valid = Service("recovered")

        def factory() -> Service:
            nonlocal attempts
            attempts += 1
            if attempts == 1:
                return cast(Any, OtherService())
            return valid

        self.container.register_factory(Service, factory)
        with self.assertRaises(CommandException):
            await self.container.resolve(Service)

        self.assertIs(await self.container.resolve(Service), valid)
        self.assertIs(await self.container.resolve(Service), valid)
        self.assertEqual(attempts, 2)

    async def test_provider_exception_does_not_poison_cache(self) -> None:
        attempts = 0
        valid = Service("recovered")

        async def factory() -> Service:
            nonlocal attempts
            attempts += 1
            if attempts == 1:
                raise RuntimeError("temporary provider failure")
            return valid

        self.container.register_factory(Service, factory)
        with self.assertRaisesRegex(RuntimeError, "temporary provider failure"):
            await self.container.resolve(Service)

        self.assertIs(await self.container.resolve(Service), valid)
        self.assertEqual(attempts, 2)


class TestConcurrentResolution(DependencyTestCase):
    async def test_concurrent_resolution_constructs_exactly_one_instance(self) -> None:
        calls = 0

        async def factory() -> Service:
            nonlocal calls
            calls += 1
            await asyncio.sleep(0.01)
            return Service("shared")

        self.container.register_factory(Service, factory)
        results = await asyncio.wait_for(
            asyncio.gather(*(self.container.resolve(Service) for _ in range(20))),
            timeout=3,
        )
        self.assertEqual(calls, 1)
        self.assertTrue(all(result is results[0] for result in results))

    async def test_different_dependency_types_can_resolve_in_parallel(self) -> None:
        first_started = asyncio.Event()
        second_started = asyncio.Event()

        async def first_factory() -> Service:
            first_started.set()
            await second_started.wait()
            return Service()

        async def second_factory() -> OtherService:
            second_started.set()
            await first_started.wait()
            return OtherService()

        self.container.register_factory(Service, first_factory)
        self.container.register_factory(OtherService, second_factory)

        # A global lock held during initialization would deadlock this test.
        first, second = await asyncio.wait_for(
            asyncio.gather(
                self.container.resolve(Service),
                self.container.resolve(OtherService),
            ),
            timeout=3,
        )
        self.assertIsInstance(first, Service)
        self.assertIsInstance(second, OtherService)

    async def test_cancelled_factory_does_not_leave_key_locked(self) -> None:
        calls = 0
        started = asyncio.Event()
        blocked = asyncio.Event()
        valid = Service("retry")

        async def factory() -> Service:
            nonlocal calls
            calls += 1
            if calls == 1:
                started.set()
                await blocked.wait()
            return valid

        self.container.register_factory(Service, factory)
        task = asyncio.create_task(self.container.resolve(Service))
        try:
            await asyncio.wait_for(started.wait(), timeout=3)
            task.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await task
        finally:
            if not task.done():
                task.cancel()
                await asyncio.gather(task, return_exceptions=True)

        resolved = await asyncio.wait_for(self.container.resolve(Service), timeout=3)
        self.assertIs(resolved, valid)
        self.assertEqual(calls, 2)

    async def test_failed_first_resolver_allows_waiting_resolver_to_retry(self) -> None:
        calls = 0
        started = asyncio.Event()
        release = asyncio.Event()
        valid = Service("retry")

        async def factory() -> Service:
            nonlocal calls
            calls += 1
            if calls == 1:
                started.set()
                await release.wait()
                raise RuntimeError("first attempt failed")
            return valid

        self.container.register_factory(Service, factory)
        first = asyncio.create_task(self.container.resolve(Service))
        second: asyncio.Task[Service] | None = None
        try:
            await asyncio.wait_for(started.wait(), timeout=3)
            second = asyncio.create_task(self.container.resolve(Service))
            release.set()
            with self.assertRaisesRegex(RuntimeError, "first attempt failed"):
                await first
            self.assertIs(await asyncio.wait_for(second, timeout=3), valid)
            self.assertEqual(calls, 2)
        finally:
            release.set()
            tasks = [first] if second is None else [first, second]
            for task in tasks:
                if not task.done():
                    task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)


class TestContainerLifecycle(DependencyTestCase):
    async def test_clear_removes_singletons_and_cached_factory_results(self) -> None:
        self.container.register_singleton(Service, Service())
        self.container.register_factory(OtherService, OtherService)
        await self.container.resolve(OtherService)

        self.container.clear()

        await self.assert_missing(Service)
        await self.assert_missing(OtherService)

    async def test_clear_removes_unresolved_providers(self) -> None:
        calls = 0

        def factory() -> Service:
            nonlocal calls
            calls += 1
            return Service()

        self.container.register_factory(Service, factory)
        self.container.clear()
        await self.assert_missing(Service)
        self.assertEqual(calls, 0)

    async def test_container_can_be_reused_after_clear(self) -> None:
        first = Service("first")
        second = Service("second")
        self.container.register_factory(Service, lambda: first)
        self.assertIs(await self.container.resolve(Service), first)
        self.container.clear()
        self.container.register_factory(Service, lambda: second)
        self.assertIs(await self.container.resolve(Service), second)

    async def test_separate_containers_do_not_share_instances(self) -> None:
        other = DependencyContainer()
        original = Service("first container")
        independent = Service("second container")
        self.container.register_singleton(Service, original)
        other.register_singleton(Service, independent)

        self.assertIs(await self.container.resolve(Service), original)
        self.assertIs(await other.resolve(Service), independent)
        self.container.clear()
        self.assertIs(await other.resolve(Service), independent)


if __name__ == "__main__":
    unittest.main()
