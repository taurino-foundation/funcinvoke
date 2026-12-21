"""Basic funcinvoke usage without an application context.

Run from the project root:
    uv run python examples/basic_usage.py
"""

from __future__ import annotations

import asyncio
from pprint import pprint
from typing import Annotated

import msgpack
from pydantic import Field

from funcinvoke.command_registry import CommandRegistry, InvokeRequest


async def main() -> None:
    registry = CommandRegistry()

    @registry.command()
    def greet(user_name: str) -> str:
        """Register a normal synchronous command."""
        return f"Hello, {user_name}!"

    @registry.command("calculate")
    async def add(
        left: int,
        right: Annotated[int, Field(ge=0)] = 0,
    ) -> int:
        """Register an asynchronous command with typed, validated arguments."""
        await asyncio.sleep(0)
        return left + right

    try:
        # Inspect the registered commands and their payload parameters.
        print("Registered commands:")
        pprint(registry.describe())

        # JavaScript can supply camelCase names for Python snake_case arguments.
        greeting = await registry.dispatch(
            InvokeRequest(
                cmd="greet",
                callback=1,
                error=2,
                payload={"userName": "Ada"},
            )
        )
        print("\nSynchronous command:")
        pprint(greeting.model_dump(mode="json"))

        # Plain dictionaries can also be validated and dispatched directly.
        result = await registry.dispatch(
            {
                "cmd": "calculate",
                "callback": 3,
                "error": 4,
                "payload": {"left": 12, "right": 30},
            }
        )
        print("\nAsynchronous command:")
        pprint(result.model_dump(mode="json"))

        # The response can be sent over a MessagePack-based transport.
        packed = result.to_bytes()
        print("\nMessagePack round trip:")
        pprint(msgpack.unpackb(packed, raw=False))

        # Invalid command parameters return a structured error response.
        invalid = await registry.dispatch(
            InvokeRequest(
                cmd="calculate",
                callback=5,
                error=6,
                payload={"left": 10, "right": -1},
            )
        )
        print("\nValidation error:")
        pprint(invalid.model_dump(mode="json"))

    finally:
        registry.close()


if __name__ == "__main__":
    asyncio.run(main())
