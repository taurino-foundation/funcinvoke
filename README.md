<div align="center">
  <img
    src="https://raw.githubusercontent.com/taurino-foundation/funcinvoke/main/docs/logo.png"
    alt="FuncInvoke logo"
    width="420"
  >
</div>

  <h1>FuncInvoke</h1>

  <p>
    A lightweight, typed, transport-independent command registry for Python.
  </p>

  <p>
    <strong>Async Execution</strong> ·
    <strong>Dependency Injection</strong> ·
    <strong>Payload Validation</strong> ·
    <strong>MessagePack Serialization</strong>
  </p>

  <p>
    <a href="#installation">Installation</a> ·
    <a href="#quick-start">Quick Start</a> ·
    <a href="#context-injection">Context Injection</a> ·
    <a href="#transport-integration">Transport Integration</a> ·
    <a href="#development">Development</a>
  </p>
</div>

---

## Overview

**FuncInvoke** is a compact command execution layer for applications that need to
invoke typed Python functions from another application, process, runtime, or
transport adapter.

Instead of manually parsing incoming requests, validating parameters, locating
handlers, and resolving application services for every command, FuncInvoke
compiles handler signatures when commands are registered and reuses the
resulting validation and dependency metadata during dispatch.

The registry is independent of any specific application framework or IPC
mechanism. It can be embedded in desktop applications, Python-backed webviews,
JavaScript bridges, local services, and other systems that need an explicit
command boundary.

FuncInvoke is an execution layer, **not** an HTTP server, WebSocket server,
network protocol implementation, or authentication framework.

## Features

- **Typed command registration:** register named Python functions directly or
  through decorators.
- **Synchronous and asynchronous handlers:** async functions execute on the
  event loop; synchronous handlers run in a worker thread.
- **Signature-driven validation:** Pydantic models are compiled from function
  annotations, defaults, and supported parameter metadata.
- **CamelCase and snake_case:** top-level command arguments accept their Python
  name or the generated camelCase equivalent.
- **Generic application context:** bind a framework-independent context of a
  known or dynamically inferred type, or operate without a context.
- **Explicit dependency injection:** inject registered services through
  `Annotated[Service, Depends()]`.
- **Lazy dependency factories:** synchronous and asynchronous factories are
  resolved on demand and their results are cached per registered type.
- **Concurrent dependency resolution:** per-type asyncio locks coordinate
  initialization so concurrent resolution of the same dependency does not
  normally construct multiple instances.
- **Lifecycle hooks and tracing:** execute before/after hooks and log command
  execution duration.
- **Structured errors:** report unsuccessful dispatches with a machine-readable
  error code, message, and optional details.
- **MessagePack serialization:** convert an invocation response into bytes for
  transport without introducing a second response envelope.

## Python compatibility

The intended Python support range is **3.10–3.14**. The project uses
`typing_extensions` for newer typing capabilities while preserving compatibility
with Python 3.10.

| Python | Target support |
| --- | --- |
| 3.10 | Yes |
| 3.11 | Yes |
| 3.12 | Yes |
| 3.13 | Yes |
| 3.14 | Yes |

The support matrix describes the intended compatibility range, not a claim that
every interpreter and platform has already passed the complete test suite.
Run the test matrix below before publishing a release.

The runtime dependencies include Pydantic 2.12+, MessagePack 1.1.2+, and
`typing_extensions`. The library also imports `pydantic_core` directly for
serialization; its installed version must remain compatible with Pydantic.

## Installation

### From a source checkout

With [uv](https://docs.astral.sh/uv/), run the following command from the project
root:

```bash
uv sync
```

To install the local library into an existing Python environment:

```bash
python -m pip install .
```

Once the distribution is published under the name `funcinvoke` on PyPI, it can
be installed with:

```bash
uv add funcinvoke
```

or:

```bash
python -m pip install funcinvoke
```

The PyPI commands assume that the distribution has been published and that the
package name is available. Use a source checkout until then.

## Quick Start

The minimal example below creates a registry without an application context,
registers a command, and executes a validated invocation.

```python
import asyncio

from funcinvoke.command_registry import CommandRegistry, InvokeRequest


async def main() -> None:
    registry = CommandRegistry()

    @registry.command()
    def greet(user_name: str) -> str:
        return f"Hello, {user_name}!"

    try:
        response = await registry.dispatch(
            InvokeRequest(
                cmd="greet",
                callback=1,
                error=2,
                payload={"userName": "Ada"},
            )
        )
        print(response.model_dump(mode="json"))
    finally:
        registry.close()


if __name__ == "__main__":
    asyncio.run(main())
```

Output:

```json
{"ok": true, "data": "Hello, Ada!"}
```

The registry automatically maps `userName` to the Python parameter
`user_name`. A payload using `user_name` is also accepted.

## Command registration and validation

Handlers can be registered using their function name, a custom public name, or
the non-decorator registration API.

The following example demonstrates validation constraints and asynchronous
execution.

```python
import asyncio
from typing import Annotated

from pydantic import Field

from funcinvoke.command_registry import CommandRegistry


async def main() -> None:
    registry = CommandRegistry()

    @registry.command("calculate")
    async def add(
        left: int,
        right: Annotated[int, Field(ge=0)] = 0,
    ) -> int:
        return left + right

    try:
        response = await registry.dispatch(
            {
                "cmd": "calculate",
                "callback": 10,
                "error": 11,
                "payload": {"left": 12, "right": 30},
            }
        )
        print(response.model_dump(mode="json"))
    finally:
        registry.close()


if __name__ == "__main__":
    asyncio.run(main())
```

Output:

```json
{"ok": true, "data": 42}
```

### Validation rules

- All handler parameters are passed by keyword. Positional-only parameters,
  variadic positional arguments, and variadic keyword arguments are rejected
  during registration.
- Parameters without defaults are required, even when their type permits
  `None`. A default of `None` makes such a parameter optional.
- Additional command payload fields are rejected.
- Both naming variants of an argument cannot be supplied in the same payload.
- Pydantic constraints such as `Field(ge=0)` are retained.
- Handler parameters follow Pydantic's normal conversion rules unless strict
  validation is explicitly requested, for example with
  `Annotated[int, Field(strict=True)]`.
- Handler type annotations must be resolvable at registration time.
- Injected parameters cannot declare defaults.
- Empty command names, duplicate command names, and the currently reserved
  `taurino.` command namespace are rejected.

## Context Injection

The generic context type is optional. When configured, the registry automatically
injects the application-owned object into parameters whose resolved annotation
matches the configured context class by identity.

An application context can contain application state, shared services, or a
framework-specific handle without requiring FuncInvoke to import the framework.

### Explicit context type

If the context class is supplied to the constructor, contextual commands may
be registered before the actual context is bound.

```python
import asyncio
from dataclasses import dataclass

from funcinvoke.command_registry import CommandRegistry, InvokeRequest


@dataclass(frozen=True)
class ApplicationContext:
    name: str
    version: str


async def main() -> None:
    registry = CommandRegistry[ApplicationContext](
        context_type=ApplicationContext,
    )

    @registry.command()
    def application_info(app: ApplicationContext) -> dict[str, str]:
        return {"name": app.name, "version": app.version}

    try:
        registry.bind(ApplicationContext("Example App", "1.0.0"))

        response = await registry.dispatch(
            InvokeRequest(cmd="application_info", callback=1, error=2)
        )
        print(response.model_dump(mode="json"))
    finally:
        registry.close()


if __name__ == "__main__":
    asyncio.run(main())
```

The caller does not supply an `app` parameter in the payload. FuncInvoke injects
the Python-side object. Additional payload fields attempting to replace injected
parameters are rejected.

### Dynamic context type

If the context type is not configured in the constructor, the first binding can
infer the concrete runtime class. This must happen **before registering
commands**, because handlers are compiled during registration.

```python
import asyncio
from dataclasses import dataclass
from typing import Any

from funcinvoke.command_registry import CommandRegistry, InvokeRequest


@dataclass
class ApplicationContext:
    name: str


async def main() -> None:
    registry = CommandRegistry[Any]()

    try:
        registry.bind(ApplicationContext("Dynamic App"))

        @registry.command()
        def application_name(app: ApplicationContext) -> str:
            return app.name

        response = await registry.dispatch(
            InvokeRequest(cmd="application_name", callback=1, error=2)
        )
        print(response.data)
    finally:
        registry.close()


if __name__ == "__main__":
    asyncio.run(main())
```

The parameter annotation still needs to match the inferred concrete class.
A static generic type argument alone does not configure runtime injection.

### No context versus a bound None

| Configuration | Behavior |
| --- | --- |
| `CommandRegistry()` | No automatic context injection until a type is configured or inferred. |
| `CommandRegistry(context_type=ApplicationContext)` | Context type is known; bind an instance before dispatching a contextual command. |
| `CommandRegistry[Any]()` followed by `bind(context)` | Infer the runtime context class before registering commands. |
| `CommandRegistry[None](context_type=type(None))` followed by `bind(None)` | Inject an actual bound `None` into parameters annotated with `None`. |

A context can be bound only once until the registry is reset with `close()`.
An incompatible context instance is rejected.

## Dependency Injection

Dependencies are separate from the application context. A dependency is
requested explicitly using `Annotated[Service, Depends()]` and registered in the
registry's dependency container.

```python
import asyncio
from dataclasses import dataclass
from typing import Annotated

from funcinvoke.command_registry import CommandRegistry, Depends, InvokeRequest


@dataclass(frozen=True)
class GreetingService:
    prefix: str = "Hello"

    def greet(self, name: str) -> str:
        return f"{self.prefix}, {name}!"


async def main() -> None:
    registry = CommandRegistry()

    async def create_service() -> GreetingService:
        return GreetingService(prefix="Welcome")

    registry.container.register_factory(GreetingService, create_service)

    @registry.command()
    def greet(
        service: Annotated[GreetingService, Depends()],
        user_name: str,
    ) -> str:
        return service.greet(user_name)

    try:
        response = await registry.dispatch(
            InvokeRequest(
                cmd="greet",
                callback=1,
                error=2,
                payload={"userName": "Ada"},
            )
        )
        print(response.data)
    finally:
        registry.close()


if __name__ == "__main__":
    asyncio.run(main())
```

Output:

```text
Welcome, Ada!
```

### Dependency lifecycle

| Registration method | Behavior |
| --- | --- |
| `register_singleton(Service, instance)` | Immediately stores an existing instance. |
| `register_factory(Service, provider)` | Lazily executes a zero-argument synchronous or asynchronous provider and caches the resulting instance. |
| `resolve(Service)` | Asynchronously resolves a registered dependency by its concrete registration key. |
| `clear()` | Removes stored instances, providers, and initialization locks. |

Despite its name, `register_factory()` does **not** create a fresh instance on
every resolve. Factory results are cached per container and registration key.
Re-registering a factory invalidates any cached instance for that key.

Providers should return an instance compatible with the registered type.
Blocking synchronous providers are not automatically moved to a worker thread;
use asynchronous providers or offload expensive initialization explicitly.

## Lifecycle Hooks

The registry supports synchronous and asynchronous before/after hooks.
Before hooks run after a matching command is located, but before its payload
is validated. After hooks are called with the command name, payload, and
structured response for completed dispatches, including returned errors.

```python
import asyncio
from typing import Any

from funcinvoke.command_registry import CommandRegistry, InvokeRequest


async def main() -> None:
    registry = CommandRegistry()

    @registry.before
    async def before(name: str, payload: dict[str, Any]) -> None:
        print(f"Starting command: {name}")

    @registry.after
    def after(
        name: str,
        payload: dict[str, Any],
        response: dict[str, Any],
    ) -> None:
        print(f"Completed command: {name}; ok={response['ok']}")

    @registry.command()
    def ping() -> str:
        return "pong"

    try:
        await registry.dispatch(
            InvokeRequest(cmd="ping", callback=1, error=2)
        )
    finally:
        registry.close()


if __name__ == "__main__":
    asyncio.run(main())
```

An exception from an after hook is logged and does not replace the command's
response. Hooks should not indiscriminately log payloads, secrets, or context
objects. Enable debug diagnostics only in trusted development environments.

## Architecture

FuncInvoke separates command compilation from runtime execution.

```mermaid
flowchart TD
    A["Register handler"] --> B["Inspect signature & type annotations"]
    B --> C["Compile parameter validator & injection metadata"]
    C --> D["Store named command"]

    E["Incoming invocation"] --> F["Validate request / locate command"]
    F --> G["Execute before hooks"]
    G --> H["Validate payload"]
    H --> I["Resolve context and injected services"]
    I --> J["Execute synchronous or asynchronous handler"]
    J --> K["Convert return value to JSON-compatible data"]
    K --> L["Create InvokeResponse"]
    L --> M["Execute after hooks"]
    M --> N["Return response to transport adapter"]
```

The request-side error paths produce structured failures where supported by the
execution layer. Invalid outer requests must be handled by the adapter.

## Transport Integration

The library does not listen for network requests or provide a JavaScript
transport. A host application supplies the adapter that receives an invocation,
calls `registry.dispatch()`, and delivers the response.

```text
JavaScript / external runtime
        |
        | InvokeRequest
        v
Host transport adapter
        |
        v
FuncInvoke CommandRegistry
        |
        | InvokeResponse
        v
Host transport adapter
        |
        | JSON or MessagePack
        v
JavaScript / external runtime
```

### Request contract

```json
{
  "cmd": "greet",
  "callback": 1,
  "error": 2,
  "payload": {
    "userName": "Ada"
  },
  "options": null
}
```

| Field | Type | Description |
| --- | --- | --- |
| `cmd` | string | Registered command name. |
| `callback` | uint32 | Success callback identifier. |
| `error` | uint32 | Error callback identifier. |
| `payload` | JSON value or null | Command arguments; dispatch accepts an object or null. |
| `options` | JSON value or null | Optional transport metadata, retained by the model but not interpreted by the registry. |

Callback identifiers are unsigned 32-bit integers (0 through 4,294,967,295).
An invalid request passed to `dispatch()` can raise a Pydantic
`ValidationError` before command execution begins. The transport must handle
this separately from an ordinary command failure.

`CommandEnvelope` optionally groups a command name, non-empty window and
webview labels, and an `InvokeRequest`. The host adapter is responsible for
routing, authorization, and checking any relationship between duplicated
command fields or labels that its protocol requires.

### Response contract

Success:

```json
{"ok": true, "data": "Hello, Ada!"}
```

Failure:

```json
{
  "ok": false,
  "data": {
    "code": "NO_HANDLER",
    "message": "No command registered as 'missing'",
    "details": null
  }
}
```

The adapter retains the original request's callback and error identifiers:
use the success callback when `response.ok` is true and the error callback
otherwise. The response itself contains only `ok` and `data`; it does not
duplicate callback IDs or embed an additional RPC response envelope.

### MessagePack

The `InvokeResponse.to_bytes()` method encodes the two-field response object
using MessagePack.

```python
import msgpack

from funcinvoke.command_registry import InvokeResponse

response = InvokeResponse(ok=True, data={"answer": 42})
encoded = response.to_bytes()
decoded = msgpack.unpackb(encoded, raw=False)

print(decoded)
```

Output:

```text
{'ok': True, 'data': {'answer': 42}}
```

Python objects returned by commands are converted through Pydantic's JSON
serialization machinery. Supported values include ordinary JSON values,
Pydantic models, dataclasses, and other types recognized by Pydantic's
serializer. This is not arbitrary Python object serialization; unsupported
objects can yield a structured execution error. Applications should not
assume binary buffers or custom objects preserve their original Python types
after conversion.

For interoperability, use finite numbers and values within the receiver's
numeric range. JavaScript Number cannot precisely represent all 64-bit
integers supported by MessagePack; use a documented string or BigInt-aware
transport convention when exact large integer values are required.

## Error Handling

| Error code | Meaning |
| --- | --- |
| `NO_HANDLER` | No command registered under the requested name. |
| `INVALID_PARAMS` | Payload has an invalid shape or a no-argument command receives arguments. |
| `VALIDATION_ERROR` | Payload does not match the compiled command parameter model. |
| `DEPENDENCY_ERROR` | Required dependency is missing or its provider returns an incompatible instance. |
| `EXECUTION_ERROR` | An unexpected exception occurs during execution or return-value conversion. |
| `INTERNAL_ERROR` | Required application context is not bound. |

Application handlers may raise a deliberate `CommandException` to return a
specific error code and a public-safe message. Its optional details should be
serializable and suitable for disclosure to the caller.

Unexpected exceptions are logged internally. With the default `debug=False`,
their exception text is omitted from the response; enabling debug can expose
internal diagnostics to callers.

Validation errors omit Pydantic's raw input and documentation URLs. Custom
validators, application-provided details, and logs must still be reviewed for
unintended disclosure.

## Public API Reference

The following symbols are available from the `funcinvoke.command_registry`
module. They may also be re-exported by the package's `__init__.py`.

| Symbol | Responsibility |
| --- | --- |
| `CommandRegistry[ContextT]` | Register, compile and dispatch typed commands. |
| `DependencyContainer` | Register, cache, resolve and clear injected dependencies. |
| `Depends` | Mark a handler parameter as an explicit dependency. |
| `InvokeRequest` | Validate the incoming invocation. |
| `InvokeResponse` | Represent an invocation outcome and encode it as MessagePack. |
| `CommandEnvelope` | Represent optional window/webview routing metadata and a nested invocation. |
| `CommandException` | Express a structured command failure. |
| `CommandErrorCode` | Enumerate command error categories. |

### CommandRegistry

| Member | Description |
| --- | --- |
| `CommandRegistry(context_type=None, container=None, debug=False, enable_tracing=True)` | Create a registry with optional context and dependency container. |
| `command(name=None)` | Decorator registering a handler; defaults to its function name. |
| `register(name, func)` | Register a handler directly. |
| `bind(context)` | Bind the application context, once until reset. |
| `context_type` | Configured or inferred context class. |
| `context_bound` | Distinguish an unbound context from a bound value, including None. |
| `dispatch(request)` | Asynchronously execute an invocation and return its outcome. |
| `before(hook)` / `after(hook)` | Register lifecycle hooks. |
| `registered_keys()` | Return a copy of the registered command names. |
| `is_registered(name)` | Check whether a command is registered. |
| `list_commands()` | Return sorted command names. |
| `describe()` | Inspect handler names, async status, payload parameters, and injected parameters. |
| `close()` | Clear commands, hooks, dependencies and the bound context. |

A caller-supplied dependency container is used directly. Closing the registry
also clears that container, so only share it with another component when this
lifecycle behavior is intentional. Close a registry after its in-flight
commands have finished; closing does not cancel tasks or automatically invoke
resource-specific cleanup methods.

## Security and operational boundaries

FuncInvoke provides an explicit registration and validation boundary, not a
complete security boundary for untrusted transports.

- Register only commands intended for the caller's trust level.
- Implement caller authentication, per-command authorization, message-size
  limits, rate limits, and routing validation in the host adapter.
- Treat handlers, dependency providers, and hooks as trusted Python code.
- Keep debug mode disabled in production unless internal error details are safe
  to expose to the caller.
- Avoid putting secrets in error details or logs.
- Synchronous handlers execute in worker threads; context objects and services
  used by them must be thread-safe or accessed through appropriate
  synchronization.
- The dependency container is designed around one asyncio event loop. Do not
  mutate registrations, clear containers, or close the registry during
  active resolutions without explicit lifecycle coordination.
- Factories are zero-argument providers, not an automatic dependency graph
  construction mechanism. Avoid circular resolution.
- Cancellation and timeouts are managed by the caller or transport adapter;
  cancelling an await does not necessarily terminate a synchronous handler
  that is already running in a worker thread.

## Examples

The repository includes executable examples:

| Example | Demonstrates |
| --- | --- |
| `examples/basic_usage.py` | Command registration, validation, execution, and MessagePack. |
| `examples/context_injection.py` | Explicit, inferred, and None contexts, service injection, and rejected context overrides. |

Run them from the project root:

```bash
uv run python examples/basic_usage.py
uv run python examples/context_injection.py
```

## Project structure

```text
funcinvoke/
├── docs/
│   └── images/
│       └── logo.png
├── examples/
│   ├── basic_usage.py
│   └── context_injection.py
├── src/
│   └── funcinvoke/
│       ├── __init__.py
│       ├── command_registry.py
│       └── py.typed
├── tests/
│   ├── test_registry.py
│   ├── test_dependencies.py
│   ├── test_validation.py
│   └── test_serialization.py
├── .gitignore
├── .python-version
├── LICENSE
├── README.md
├── pyproject.toml
└── uv.lock
```

This layout assumes the package and distribution have been renamed to
`funcinvoke`. If an earlier checkout still uses `functioninvoke`, update the
package directory, imports in examples/tests, project metadata, build module
name, and coverage source consistently.

## Development

The project uses uv for dependency and environment management, uv_build as the
build backend, Ruff for linting and formatting, Pyright for static type
checking, and pytest for tests and coverage.

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest -v
```

To format code or apply safe lint fixes:

```bash
uv run ruff check . --fix
uv run ruff format .
```

### Coverage

Run statement and branch coverage together with:

```bash
uv run pytest --cov=funcinvoke --cov-branch --cov-report=term-missing
```

Generate an interactive HTML coverage report:

```bash
uv run pytest --cov=funcinvoke --cov-branch --cov-report=html
```

Open `htmlcov/index.html` locally. Set a coverage threshold in the coverage
configuration or CI command if coverage regression protection is required.
Coverage measures executed code, not correctness or security.

### Compatibility test matrix

Run the test suite against every targeted Python version:

```bash
uv run --python 3.10 pytest
uv run --python 3.11 pytest
uv run --python 3.12 pytest
uv run --python 3.13 pytest
uv run --python 3.14 pytest
```

The first release should pass this matrix, linting, formatting and type
checking, with the known expected failures below resolved or explicitly
documented.

### Build

From the repository root:

```bash
uv build
```

The build produces a wheel and source distribution in `dist/`. Inspect the
artifacts and verify installation into a clean environment before release.
The package should include the `py.typed` marker if it advertises inline type
information to external type checkers.

## Project status and known limitations

FuncInvoke is an early-stage library. Its core architecture and test suite are
in place, but the following edge cases remain relevant in the current
implementation:

- A singleton registered with the value None can be confused with a missing
  cached dependency. Cache lookup should check key membership rather than
  testing the stored value against None.
- Non-finite floating-point numbers (NaN and positive or negative infinity)
  may be accepted in payloads and serialized results although they are not
  standard JSON numbers.
- Extremely large Python integers can survive dispatch and subsequently fail
  MessagePack packing. The transport should enforce the intended numeric
  range, and the registry should reject unencodable results before reporting
  a successful response.
- A generic context annotation does not eliminate dynamic type checking:
  runtime class configuration and exact annotation matching are still
  necessary.

Regression tests marked as expected failures document these edge cases.
Remove the expected-failure markers once their underlying defects are
resolved, and rerun the complete compatibility matrix.

## Contributing

Contributions should preserve Python 3.10 compatibility, include focused
regression tests for behavior changes, and keep the public invocation contract
consistent. Run the development checks before submitting changes.

For new public APIs, provide examples and document the expected error and
lifecycle behavior. For corrections, prefer a failing regression test that
reproduces the issue before implementing the fix.

## License

See [LICENSE](LICENSE) for the licensing terms of this project.

---

<div align="center">
  <strong>FuncInvoke</strong><br />
  Typed command execution, independent of the transport.
</div>
