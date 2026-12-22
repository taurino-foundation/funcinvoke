from __future__ import annotations

from tempfile import SpooledTemporaryFile
from typing import Annotated

import pytest

from funcinvoke import CommandRegistry, File, UploadFile


@pytest.mark.asyncio
async def test_upload_file() -> None:
    registry = CommandRegistry()

    @registry.command()
    async def upload_document(
        title: str,
        document: Annotated[UploadFile, File()],
    ) -> dict:
        return {
            "title": title,
            "filename": document.filename,
            "content_type": document.content_type,
            "size": document.size,
            "content": (await document.read()).decode("utf-8"),
        }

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
            files={"document": upload},
        )

        assert response.ok is True

        assert response.data == {
            "title": "My document",
            "filename": "example.txt",
            "content_type": "text/plain",
            "size": len(content),
            "content": content.decode("utf-8"),
        }

        assert not upload.closed

    assert upload.closed


@pytest.mark.asyncio
async def test_upload_bytes() -> None:
    registry = CommandRegistry()

    @registry.command()
    async def upload_document(
        document: Annotated[bytes, File()],
    ) -> dict:
        return {"size": len(document)}

    content = b"Binary content"

    temporary_file = SpooledTemporaryFile(mode="w+b")
    temporary_file.write(content)
    temporary_file.seek(0)

    async with UploadFile(
        temporary_file,
        filename="example.bin",
        size=len(content),
    ) as upload:
        response = await registry.dispatch(
            {
                "cmd": "upload_document",
                "callback": 1,
                "error": 2,
                "payload": {},
            },
            files={"document": upload},
        )

        assert response.ok is True
        assert response.data == {"size": len(content)}


@pytest.mark.asyncio
async def test_missing_upload_file() -> None:
    registry = CommandRegistry()

    @registry.command()
    async def upload_document(document: UploadFile) -> str:
        return document.filename or ""

    response = await registry.dispatch(
        {
            "cmd": "upload_document",
            "callback": 1,
            "error": 2,
            "payload": {},
        }
    )

    assert response.ok is False
    assert isinstance(response.data, dict)
    assert response.data["code"] == "FILE_REQUIRED"


@pytest.mark.asyncio
async def test_upload_file_too_large() -> None:
    registry = CommandRegistry()

    @registry.command()
    async def upload_document(
        document: Annotated[UploadFile, File(max_bytes=5)],
    ) -> int:
        return document.size

    content = b"This file is too large"

    temporary_file = SpooledTemporaryFile(mode="w+b")
    temporary_file.write(content)
    temporary_file.seek(0)

    async with UploadFile(
        temporary_file,
        filename="large.txt",
        size=len(content),
    ) as upload:
        response = await registry.dispatch(
            {
                "cmd": "upload_document",
                "callback": 1,
                "error": 2,
                "payload": {},
            },
            files={"document": upload},
        )

        assert response.ok is False
        assert isinstance(response.data, dict)
        assert response.data["code"] == "FILE_TOO_LARGE"