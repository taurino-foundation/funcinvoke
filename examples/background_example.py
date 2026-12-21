from __future__ import annotations

import asyncio
from typing import Annotated

from funcinvoke.background import BackgroundTasks
from funcinvoke.command_registry import CommandRegistry, Depends


registry = CommandRegistry()



async def send_notification(username: str) -> None:
    print("Background task started")

    await asyncio.sleep(5)

    print(f"Notification sent to {username}")


@registry.command()
async def create_user(
    username: str,
    background_tasks: Annotated[BackgroundTasks, Depends()],
) -> dict[str, str]:

    background_tasks.add_task(send_notification, username)

    return {
        "username": username,
        "status": "created",
    }


async def main() -> None:
    response = await registry.dispatch(
        {
            "cmd": "create_user",
            "callback": 1,
            "error": 2,
            "payload": {
                "username": "Engineer",
            },
        }
    )

    print("Response:", response.model_dump())

    await response.run_background()


if __name__ == "__main__":
    asyncio.run(main())