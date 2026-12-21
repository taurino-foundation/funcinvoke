from __future__ import annotations

import anyio
import pytest

from funcinvoke.background import BackgroundTasks
from funcinvoke.command_registry import CommandRegistry


@pytest.mark.asyncio
async def test_background_task_does_not_block_commands() -> None:
    registry = CommandRegistry()

    started = anyio.Event()
    release = anyio.Event()
    finished = anyio.Event()

    async def background_worker() -> None:
        started.set()

        # Simulate a long-running asynchronous operation.
        await release.wait()

        finished.set()

    @registry.command()
    async def start_task(tasks: BackgroundTasks) -> str:
        tasks.add_task(background_worker)
        return "started"

    @registry.command()
    async def ping() -> str:
        return "pong"

    response = await registry.dispatch(
        {
            "cmd": "start_task",
            "callback": 1,
            "error": 2,
            "payload": {},
        }
    )

    assert response.ok is True
    assert response.data == "started"

    # Background task must not run before response dispatch.
    assert not started.is_set()
    assert not finished.is_set()

    with anyio.fail_after(5):
        async with anyio.create_task_group() as task_group:
            task_group.start_soon(response.run_background)

            await started.wait()

            assert not finished.is_set()

            # Execute another command while background work is running.
            ping_response = await registry.dispatch(
                {
                    "cmd": "ping",
                    "callback": 3,
                    "error": 4,
                    "payload": {},
                }
            )

            assert ping_response.ok is True
            assert ping_response.data == "pong"

            # Background task is still running.
            assert not finished.is_set()

            # Allow the background task to finish.
            release.set()

            await finished.wait()

    assert finished.is_set()



"""
from __future__ import annotations

import anyio
import msgpack

from funcinvoke.command_registry import CommandRegistry
from taunicorn.security import SecureConnection


async def handle_connection(
    connection: SecureConnection,
    registry: CommandRegistry,
) -> None:

    async with anyio.create_task_group() as background_group:
        while True:
            # Receive a complete authenticated message.
            raw_request = await connection.receive()

            # Deserialize the invoke request.
            request = msgpack.unpackb(raw_request, raw=False)

            # Validate and execute the command.
            response = await registry.dispatch(request)

            # Send the result before executing background tasks.
            await connection.send(response.to_bytes())

            # Schedule background tasks without waiting for completion.
            background_group.start_soon(response.run_background)


"""
