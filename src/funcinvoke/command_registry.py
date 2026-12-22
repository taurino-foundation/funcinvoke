"""Transport-neutral command registry for JavaScript invoke requests.

Python 3.10–3.14. Runtime dependencies (install separately):
    pydantic>=2.12,<3
    msgpack>=1.1.2,<2
    typing-extensions>=4.14.1,<5
    anyio>=4.16.0,<6
    exceptiongroup>=1.0,<2 (Python 3.10 only)

Usage:
    registry = CommandRegistry()  # No automatic context injection.
    registry = CommandRegistry(context_type=ApplicationContext)
    registry.bind(context)  # May also be called after command registration.

    # Dynamic type discovery (bind before registering commands):
    registry = CommandRegistry[Any]()
    registry.bind(context)

The configured context class is matched by identity against a handler's
resolved parameter annotation. The context is never accepted from JS payloads.
Use context_type=type(None) and bind(None) to inject an actual None value;
context_type=None leaves automatic context injection unconfigured.
"""  # noqa: RUF002

from __future__ import annotations

import asyncio
import inspect
import logging
import time
from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass
from enum import Enum
from typing import (
    Annotated,
    Any,
    Generic,
    cast,
    get_args,
    get_origin,
    get_type_hints,
)

import msgpack
from pydantic import (
    AliasChoices,
    BaseModel,
    ConfigDict,
    Field,
    PrivateAttr,
    ValidationError,
    create_model,
)
from pydantic.types import JsonValue
from pydantic_core import to_jsonable_python
from typing_extensions import Self, TypeVar

from .background import BackgroundTasks
from .datastructures import File, UploadFile

log = logging.getLogger(__name__)
T = TypeVar("T")
ContextT = TypeVar("ContextT", default=None)
CommandFn = Callable[..., Any]
Provider = Callable[[], Any | Awaitable[Any]]
BeforeHook = Callable[[str, dict[str, Any]], Any]
AfterHook = Callable[[str, dict[str, Any], dict[str, Any]], Any]


UInt32 = Annotated[int, Field(strict=True, ge=0, le=0xFFFF_FFFF)]


class InvokeRequest(BaseModel):
    """JS -> JS -> Python. Identical field names to JS InvokeRequest."""

    model_config = ConfigDict(extra="ignore", strict=True)

    cmd: str
    callback: UInt32
    error: UInt32
    payload: JsonValue = None
    options: JsonValue | None = None

    @classmethod
    def from_any(
        cls,
        data: Any,
    ) -> Self:
        return cls.model_validate(data)


class InvokeResponse(BaseModel):
    """Transport-neutral command response with optional background tasks."""

    model_config = ConfigDict(extra="forbid")

    ok: bool
    data: JsonValue

    _background_tasks: BackgroundTasks | None = PrivateAttr(default=None)

    def attach_background(self, tasks: BackgroundTasks) -> None:
        self._background_tasks = tasks

    async def run_background(self) -> None:
        tasks = self._background_tasks

        # Detach before execution to prevent accidental double execution.
        self._background_tasks = None

        if tasks is None:
            return

        try:
            await tasks()
        except Exception:
            log.exception("Background task execution failed")

    def to_bytes(self) -> bytes:
        packed = msgpack.packb(
            self.model_dump(mode="json"),
            use_bin_type=True,
        )

        if not isinstance(packed, bytes):
            raise TypeError("MessagePack serialization must return bytes")

        return packed


class CommandErrorCode(str, Enum):
    NO_HANDLER = "NO_HANDLER"
    INVALID_PARAMS = "INVALID_PARAMS"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    DEPENDENCY_ERROR = "DEPENDENCY_ERROR"
    EXECUTION_ERROR = "EXECUTION_ERROR"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    FILE_REQUIRED = "FILE_REQUIRED"
    FILE_TOO_LARGE = "FILE_TOO_LARGE"
    INVALID_FILE = "INVALID_FILE"

    def __str__(self) -> str:
        return self.value

    def __format__(self, format_spec: str) -> str:
        return format(self.value, format_spec)


class CommandException(Exception):
    def __init__(
        self,
        code: CommandErrorCode,
        message: str,
        details: Any = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details


@dataclass(frozen=True, slots=True)
class Depends:
    """Explicit dependency injection: Annotated[Service, Depends()]."""


class DependencyContainer:
    def __init__(self) -> None:
        self._singletons: dict[type[Any], Any] = {}
        self._providers: dict[type[Any], Provider] = {}
        self._locks: dict[type[Any], asyncio.Lock] = {}

    def register_singleton(self, dep_type: type[T], instance: T) -> None:
        if not isinstance(instance, dep_type):
            raise TypeError(f"Expected instance of {dep_type.__name__}")
        self._singletons[dep_type] = instance

    def register_factory(
        self,
        dep_type: type[T],
        provider: Callable[[], T | Awaitable[T]],
    ) -> None:
        self._providers[dep_type] = provider
        self._singletons.pop(dep_type, None)

    async def resolve(self, dep_type: type[T]) -> T:
        existing = self._singletons.get(dep_type)
        if existing is not None:
            return cast(T, existing)

        if dep_type not in self._providers:
            raise CommandException(
                CommandErrorCode.DEPENDENCY_ERROR,
                f"No provider for {dep_type.__name__}",
            )

        lock = self._locks.setdefault(dep_type, asyncio.Lock())
        async with lock:
            if dep_type not in self._singletons:
                provided = self._providers[dep_type]()
                if inspect.isawaitable(provided):
                    provided = await provided
                if not isinstance(provided, dep_type):
                    raise CommandException(
                        CommandErrorCode.DEPENDENCY_ERROR,
                        f"Provider returned the wrong type for {dep_type.__name__}",
                    )
                self._singletons[dep_type] = provided
            return cast(T, self._singletons[dep_type])

    def clear(self) -> None:
        self._singletons.clear()
        self._providers.clear()
        self._locks.clear()


@dataclass(frozen=True, slots=True)
class FileParameter:
    as_bytes: bool
    max_bytes: int


@dataclass(frozen=True, slots=True)
class CompiledCommand:
    func: CommandFn
    validator: type[BaseModel] | None
    injections: dict[str, type[Any] | None]
    file_parameters: dict[str, FileParameter]


class CommandRegistry(Generic[ContextT]):
    """Execute commands independently of the application and IPC transport.

    Supply a context class explicitly to register contextual commands before
    binding. Otherwise, bind first to infer the class at runtime.
    A registry without a configured context also supports ordinary commands.
    """

    def __init__(
        self,
        *,
        context_type: type[ContextT] | None = None,
        container: DependencyContainer | None = None,
        debug: bool = False,
        enable_tracing: bool = True,
    ) -> None:
        if context_type is not None and (not isinstance(context_type, type) or context_type is Any):
            raise TypeError("context_type must be a concrete class or None")

        self._configured_context_type = context_type
        self._context_type: type[ContextT] | None = context_type
        self._context: ContextT | None = None
        self._context_bound = False
        self._handlers: dict[str, CompiledCommand] = {}
        self._registered_keys: set[str] = set()
        self.container = container if container is not None else DependencyContainer()
        self._before: list[BeforeHook] = []
        self._after: list[AfterHook] = []
        self._debug = debug
        self._enable_tracing = enable_tracing

    @property
    def context_type(self) -> type[ContextT] | None:
        """The explicit or dynamically inferred runtime context class."""
        return self._context_type

    @property
    def context_bound(self) -> bool:
        """Distinguish a missing context from a bound None value."""
        return self._context_bound

    def bind(self, context: ContextT) -> None:
        """Bind once, inferring the context class when not configured."""
        if self._context_bound:
            raise RuntimeError("CommandRegistry already bound")

        if self._context_type is None:
            if self._handlers:
                raise RuntimeError(
                    "Cannot infer context type after registering commands; "
                    "bind first or configure context_type in the constructor"
                )
            self._context_type = type(context)
        elif not isinstance(context, self._context_type):
            raise TypeError(
                f"Expected context of type {self._context_type.__name__}, "
                f"got {type(context).__name__}"
            )

        self._context = context
        self._context_bound = True

    def before(self, hook: BeforeHook) -> BeforeHook:
        self._before.append(hook)
        return hook

    def after(self, hook: AfterHook) -> AfterHook:
        self._after.append(hook)
        return hook

    def command(self, name: str | None = None) -> Callable[[CommandFn], CommandFn]:
        def decorator(func: CommandFn) -> CommandFn:
            self.register(name if name is not None else func.__name__, func)
            return func

        return decorator

    def register(self, name: str, func: CommandFn) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Command name must be a non-empty string")
        if name.startswith("taurino."):
            raise ValueError("The 'taurino.' namespace is reserved")
        if name in self._registered_keys:
            raise ValueError(f"Duplicate command: {name}")

        compiled = self._compile(func)  # Compile before updating either collection.
        self._handlers[name] = compiled
        self._registered_keys.add(name)

    def registered_keys(self) -> set[str]:
        """A copy of the registered command names for later use."""
        return self._registered_keys.copy()

    def is_registered(self, name: str) -> bool:
        return name in self._registered_keys

    def list_commands(self) -> list[str]:
        return sorted(self._registered_keys)

    def describe(self) -> dict[str, Any]:
        return {
            name: {
                "handler": f"{compiled.func.__module__}.{compiled.func.__qualname__}",
                "async": inspect.iscoroutinefunction(compiled.func),
                "params": (
                    list(compiled.validator.model_fields) if compiled.validator is not None else []
                ),
                "injected": list(compiled.injections),
                **(
                    {
                        "files": {
                            name: {
                                "as_bytes": definition.as_bytes,
                                "max_bytes": definition.max_bytes,
                            }
                            for name, definition in compiled.file_parameters.items()
                        }
                    }
                    if compiled.file_parameters
                    else {}
                ),
            }
            for name, compiled in self._handlers.items()
        }

    def _compile(self, func: CommandFn) -> CompiledCommand:
        if not callable(func):
            raise TypeError("Command handler must be callable")

        signature = inspect.signature(func)
        hints = get_type_hints(func, include_extras=True)
        fields: dict[str, Any] = {}
        injections: dict[str, type[Any] | None] = {}
        file_parameters: dict[str, FileParameter] = {}

        for name, parameter in signature.parameters.items():
            if parameter.kind not in (
                inspect.Parameter.KEYWORD_ONLY,
                inspect.Parameter.POSITIONAL_OR_KEYWORD,
            ):
                raise TypeError(
                    "Commands only accept named arguments, not positional-only, *args or **kwargs"
                )

            hinted = hints.get(name, Any)
            dependency = False
            base = hinted
            metadata: list[Any] = []
            if get_origin(hinted) is Annotated:
                base, *metadata = get_args(hinted)
                dependency = any(isinstance(meta, Depends) for meta in metadata)

            # File parameters are supplied by the transport, not by JSON validation.
            markers = [meta for meta in metadata if isinstance(meta, File)]
            if len(markers) > 1:
                raise TypeError(f"Parameter '{name}' has multiple File declarations")

            marker = markers[0] if markers else None
            if marker is not None or base is UploadFile:
                if dependency:
                    raise TypeError("File parameters cannot use Depends()")
                if base is not bytes and base is not UploadFile:
                    raise TypeError("File() requires bytes or UploadFile")
                if parameter.default is not inspect.Parameter.empty:
                    raise TypeError(f"File parameter '{name}' cannot have a default")

                options = marker if marker is not None else File()
                file_parameters[name] = FileParameter(
                    as_bytes=base is bytes,
                    max_bytes=options.max_bytes,
                )
                continue

            # Background tasks are scoped to a single command invocation.
            if base is BackgroundTasks:
                if parameter.default is not inspect.Parameter.empty:
                    raise TypeError(
                        f"Injected parameter '{name}' cannot have a default"
                    )

                injections[name] = BackgroundTasks
                continue

            is_context = self._context_type is not None and base is self._context_type
            if is_context or dependency:
                if parameter.default is not inspect.Parameter.empty:
                    raise TypeError(f"Injected parameter '{name}' cannot have a default")
                if is_context:
                    injections[name] = None
                elif isinstance(base, type) and base is not Any:
                    injections[name] = base
                else:
                    raise TypeError("Depends requires a concrete class")
                continue

            # Keep non-DI Annotated metadata for Pydantic (e.g. Field constraints).

            # JS commonly sends camelCase, while Python uses snake_case.
            # Both spellings are accepted; sending both is rejected as an extra field.
            parts = name.split("_")
            camel_name = parts[0] + "".join(part.capitalize() for part in parts[1:])
            default = ... if parameter.default is inspect.Parameter.empty else parameter.default
            if camel_name != name:
                fields[name] = (
                    hinted,
                    Field(
                        default=default,
                        validation_alias=AliasChoices(name, camel_name),
                    ),
                )
            else:
                fields[name] = (hinted, default)

        validator = (
            create_model(
                f"Command_{func.__name__}_Params",
                __config__=ConfigDict(extra="forbid"),
                **fields,
            )
            if fields
            else None
        )
        return CompiledCommand(
            func=func,
            validator=validator,
            injections=injections,
            file_parameters=file_parameters,
        )

    async def dispatch(
        self,
        request: InvokeRequest | Mapping[str, Any],
        *,
        files: Mapping[str, UploadFile] | None = None,
    ) -> InvokeResponse:
        """Run a JS invoke request and return a transport-neutral outcome.

        The transport must catch malformed *envelopes* that fail request validation.
        A valid request always yields a response, including handler failures.
        After sending a successful response, the transport must await
        response.run_background() or schedule it in a managed task group.

        The caller supplies complete, size-checked uploads using Python parameter
        names and owns their lifetime, including after-dispatch background work.
        """
        if not isinstance(request, InvokeRequest):
            request = InvokeRequest.model_validate(request)

        started = time.perf_counter()
        payload: dict[str, Any] = {}
        response: InvokeResponse
        background_tasks = BackgroundTasks()

        try:
            if request.payload is None:
                payload = {}
            elif isinstance(request.payload, dict):
                payload = request.payload
            else:
                raise CommandException(
                    CommandErrorCode.INVALID_PARAMS,
                    "Invoke payload must be a JSON object or null",
                )

            command = self._handlers.get(request.cmd)
            if command is None:
                raise CommandException(
                    CommandErrorCode.NO_HANDLER,
                    f"No command registered as '{request.cmd}'",
                )

            for hook in self._before:
                await self._invoke_hook(hook, request.cmd, payload)

            if command.validator is None:
                if payload:
                    raise CommandException(
                        CommandErrorCode.INVALID_PARAMS,
                        "This command accepts no payload parameters",
                    )
                bound: dict[str, Any] = {}
            else:
                try:
                    validated = command.validator.model_validate(payload)
                except ValidationError as exc:
                    raise CommandException(
                        CommandErrorCode.VALIDATION_ERROR,
                        "Command payload validation failed",
                        exc.errors(include_input=False, include_url=False),
                    ) from exc
                bound = {name: getattr(validated, name) for name in command.validator.model_fields}

            # Files are separate from the JSON payload and are invocation-scoped.
            uploaded_files = files if files is not None else {}
            unexpected_files = set(uploaded_files) - set(command.file_parameters)
            if unexpected_files:
                raise CommandException(
                    CommandErrorCode.INVALID_FILE,
                    "Unexpected uploaded files",
                    {"files": sorted(unexpected_files)},
                )

            for name, definition in command.file_parameters.items():
                upload = uploaded_files.get(name)
                if upload is None:
                    raise CommandException(
                        CommandErrorCode.FILE_REQUIRED,
                        f"File '{name}' is required",
                    )
                if not isinstance(upload, UploadFile) or upload.closed:
                    raise CommandException(
                        CommandErrorCode.INVALID_FILE,
                        f"File '{name}' is not an open UploadFile",
                    )
                if upload.size > definition.max_bytes:
                    raise CommandException(
                        CommandErrorCode.FILE_TOO_LARGE,
                        f"File '{name}' exceeds the maximum size",
                        {"max_bytes": definition.max_bytes, "received_bytes": upload.size},
                    )

                await upload.seek(0)
                if definition.as_bytes:
                    content = await upload.read(definition.max_bytes + 1)
                    if len(content) > definition.max_bytes:
                        raise CommandException(
                            CommandErrorCode.FILE_TOO_LARGE,
                            f"File '{name}' exceeds the maximum size",
                            {"max_bytes": definition.max_bytes},
                        )
                    if len(content) != upload.size:
                        raise CommandException(
                            CommandErrorCode.INVALID_FILE,
                            f"File '{name}' size does not match the uploaded data",
                        )
                    bound[name] = content
                else:
                    bound[name] = upload

            for name, dep_type in command.injections.items():
                if dep_type is BackgroundTasks:
                    bound[name] = background_tasks

                elif dep_type is None:
                    if not self._context_bound:
                        raise CommandException(
                            CommandErrorCode.INTERNAL_ERROR,
                            "Command context is not bound",
                        )

                    bound[name] = self._context

                else:
                    bound[name] = await self.container.resolve(dep_type)

            if inspect.iscoroutinefunction(command.func):
                value = await command.func(**bound)
            else:
                # Avoid blocking the Python IPC event loop.
                value = await asyncio.to_thread(command.func, **bound)
                if inspect.isawaitable(value):
                    value = await value

            # Ensure that JS receives JSON-compatible data for JS callbacks.
            response = InvokeResponse(ok=True, data=to_jsonable_python(value))
        except CommandException as exc:
            response = self._error_response(exc.code, exc.message, exc.details)
        except Exception as exc:
            log.exception("Command '%s' failed", request.cmd)
            response = self._error_response(
                CommandErrorCode.EXECUTION_ERROR,
                "Command execution failed",
                str(exc) if self._debug else None,
            )

        if self._enable_tracing:
            log.debug(
                "Command '%s' completed (ok=%s, elapsed_ms=%.3f)",
                request.cmd,
                response.ok,
                (time.perf_counter() - started) * 1000,
            )

        for hook in self._after:
            try:
                await self._invoke_hook(
                    hook, request.cmd, payload, response.model_dump(mode="json")
                )
            except Exception:
                log.exception("Command after-hook failed")

        if response.ok and background_tasks.tasks:
            response.attach_background(background_tasks)

        return response

    @staticmethod
    async def _invoke_hook(func: Callable[..., Any], *args: Any) -> None:
        if inspect.iscoroutinefunction(func):
            await func(*args)
        else:
            value = await asyncio.to_thread(func, *args)
            if inspect.isawaitable(value):
                await value

    @staticmethod
    def _error_response(
        code: CommandErrorCode,
        message: str,
        details: Any = None,
    ) -> InvokeResponse:
        return InvokeResponse(
            ok=False,
            data={
                "code": code.value,
                "message": message,
                "details": to_jsonable_python(details),
            },
        )

    def close(self) -> None:
        self.container.clear()
        self._handlers.clear()
        self._registered_keys.clear()
        self._before.clear()
        self._after.clear()
        self._context = None
        self._context_bound = False
        self._context_type = self._configured_context_type
