from __future__ import annotations

from dataclasses import dataclass
from typing import BinaryIO

from .concurrency import run_in_threadpool


class UploadFile:
    __slots__ = (
        "content_type",
        "file",
        "filename",
        "size",
    )

    def __init__(
        self,
        file: BinaryIO,
        *,
        filename: str | None = None,
        content_type: str | None = None,
        size: int,
    ) -> None:
        if size < 0:
            raise ValueError("File size cannot be negative")

        self.file = file
        self.filename = filename
        self.content_type = content_type
        self.size = size

    @property
    def closed(self) -> bool:
        return self.file.closed

    async def read(self, size: int = -1) -> bytes:
        return await run_in_threadpool(self.file.read, size)

    async def seek(self, offset: int) -> None:
        await run_in_threadpool(self.file.seek, offset)

    async def tell(self) -> int:
        return await run_in_threadpool(self.file.tell)

    async def close(self) -> None:
        await run_in_threadpool(self.file.close)

    async def __aenter__(self) -> UploadFile:
        return self

    async def __aexit__(
        self,
        *args: object,
    ) -> None:
        await self.close()




@dataclass(frozen=True, slots=True)
class File:
    """Declare an uploaded file parameter."""

    max_bytes: int = 16 * 1024 * 1024

    def __post_init__(self) -> None:
        if self.max_bytes <= 0:
            raise ValueError("max_bytes must be greater than zero")