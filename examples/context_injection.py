"""Typed and dynamically inferred context injection in funcinvoke.

Run from the project root:
    uv run python examples/context_injection.py
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pprint import pprint
from typing import Annotated, Any

from funcinvoke.command_registry import CommandRegistry, Depends, InvokeRequest


@dataclass(frozen=True)
class ApplicationContext:
    """An example application-owned service context, independent of Taurino."""

    name: str
    version: str


@dataclass(frozen=True)
class GreetingService:
    prefix: str = "Hello"

    def greet(self, user: str) -> str:
        return f"{self.prefix}, {user}!"


async def explicit_context() -> None:
    """A known context type permits registering commands before binding."""
    registry = CommandRegistry[ApplicationContext](context_type=ApplicationContext)

    @registry.command()
    def greet(
        app: ApplicationContext,
        service: Annotated[GreetingService, Depends()],
        user_name: str,
    ) -> dict[str, str]:
        # Only user_name comes from the client; the other two arguments are injected.
        return {
            "message": service.greet(user_name),
            "application": app.name,
            "version": app.version,
        }

    try:
        registry.container.register_singleton(GreetingService, GreetingService())
        registry.bind(ApplicationContext(name="Example app", version="1.0.0"))

        print("Explicit context injection:")
        result = await registry.dispatch(
            InvokeRequest(
                cmd="greet",
                callback=1,
                error=2,
                payload={"userName": "Ada"},
            )
        )
        pprint(result.model_dump(mode="json"))

        # A client cannot replace the trusted application context through its payload.
        invalid = await registry.dispatch(
            InvokeRequest(
                cmd="greet",
                callback=3,
                error=4,
                payload={"userName": "Ada", "app": {"name": "untrusted", "version": "0"}},
            )
        )
        print("\nAttempt to override injected context:")
        pprint(invalid.model_dump(mode="json"))

    finally:
        registry.close()


async def dynamic_context(context: Any) -> None:
    """Bind before registering commands when the context type is inferred."""
    registry = CommandRegistry[Any]()

    try:
        registry.bind(context)

        @registry.command()
        def application_info(app: ApplicationContext) -> dict[str, str]:
            return {"name": app.name, "version": app.version}

        print("\nDynamically inferred context type:")
        print(registry.context_type)
        result = await registry.dispatch(InvokeRequest(cmd="application_info", callback=5, error=6))
        pprint(result.model_dump(mode="json"))

    finally:
        registry.close()


async def nullable_context() -> None:
    """The bound flag distinguishes an injected None from an unbound context."""
    registry = CommandRegistry[None](context_type=type(None))

    @registry.command()
    def has_none_context(context: None) -> bool:
        return context is None

    try:
        registry.bind(None)

        print("\nAn explicitly bound None context:")
        result = await registry.dispatch(InvokeRequest(cmd="has_none_context", callback=7, error=8))
        pprint(result.model_dump(mode="json"))

    finally:
        registry.close()


async def main() -> None:
    await explicit_context()
    await dynamic_context(ApplicationContext(name="Dynamic app", version="2.0.0"))
    await nullable_context()


if __name__ == "__main__":
    asyncio.run(main())
