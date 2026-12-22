from __future__ import annotations

import asyncio
from tempfile import SpooledTemporaryFile
from typing import Annotated

from funcinvoke import CommandRegistry, File, UploadFile

registry = CommandRegistry()


@registry.command()
async def upload_document(
    title: str,
    document: Annotated[UploadFile, File()],
) -> dict:

    content = await document.read()

    return {
        "title": title,
        "filename": document.filename,
        "content_type": document.content_type,
        "size": document.size,
        "content": content.decode("utf-8"),
    }


async def main() -> None:
    content = b"Hello from funcinvoke!"

    temporary_file = SpooledTemporaryFile(
        max_size=1024 * 1024,
        mode="w+b",
    )

    temporary_file.write(content)
    temporary_file.seek(0)

    upload = UploadFile(
        temporary_file,
        filename="example.txt",
        content_type="text/plain",
        size=len(content),
    )

    async with upload:
        response = await registry.dispatch(
            {
                "cmd": "upload_document",
                "callback": 1,
                "error": 2,
                "payload": {
                    "title": "My document",
                },
            },
            files={
                "document": upload,
            },
        )

        print(response.model_dump())

        await response.run_background()


if __name__ == "__main__":
    asyncio.run(main())