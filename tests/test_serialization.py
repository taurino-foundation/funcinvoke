"""Wire-format tests for InvokeResponse and the command serialization pipeline."""

from __future__ import annotations

import json
import math
import unittest
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from enum import Enum
from typing import Any
from uuid import UUID

import msgpack
from pydantic import BaseModel, ValidationError
from pydantic.types import JsonValue

from funcinvoke.command_registry import (
    CommandErrorCode,
    CommandException,
    CommandRegistry,
    InvokeRequest,
    InvokeResponse,
)


class Status(str, Enum):
    READY = "ready"


@dataclass
class Record:
    name: str
    count: int


class ResultModel(BaseModel):
    name: str
    values: list[int]


def request(cmd: str, payload: JsonValue = None) -> InvokeRequest:
    return InvokeRequest(cmd=cmd, callback=10, error=20, payload=payload)


def unpack(response: InvokeResponse) -> Any:
    return msgpack.unpackb(response.to_bytes(), raw=False)


class TestInvokeResponse(unittest.TestCase):
    def test_success_wire_shape_contains_only_ok_and_data(self) -> None:
        response = InvokeResponse(ok=True, data={"answer": 42})
        encoded = response.to_bytes()
        self.assertIsInstance(encoded, bytes)
        self.assertEqual(unpack(response), {"ok": True, "data": {"answer": 42}})

    def test_error_wire_shape_preserves_structured_data(self) -> None:
        data: JsonValue = {
            "code": "INVALID_PARAMS",
            "message": "Invalid parameter",
            "details": {"field": "name"},
        }
        response = InvokeResponse(ok=False, data=data)
        self.assertEqual(unpack(response), {"ok": False, "data": data})

    def test_response_rejects_missing_required_fields(self) -> None:
        for value in ({}, {"ok": True}, {"data": None}):
            with self.subTest(value=value), self.assertRaises(ValidationError):
                InvokeResponse.model_validate(value)

    def test_response_rejects_extra_envelope_fields(self) -> None:
        with self.assertRaises(ValidationError):
            InvokeResponse.model_validate({"ok": True, "data": None, "callback": 10})

    def test_json_scalars_and_unicode_round_trip(self) -> None:
        values: list[JsonValue] = [None, False, True, 0, -42, 3.125, "", "Grüße 🌍"]
        for value in values:
            with self.subTest(value=value):
                response = InvokeResponse(ok=True, data=value)
                decoded = unpack(response)
                self.assertEqual(decoded, {"ok": True, "data": value})
                self.assertIs(type(decoded["data"]), type(value))

    def test_nested_structures_round_trip(self) -> None:
        data: JsonValue = {
            "items": [1, {"active": False}, [], None],
            "metadata": {"name": "Ada", "empty": {}},
        }
        self.assertEqual(unpack(InvokeResponse(ok=True, data=data))["data"], data)

    def test_messagepack_integer_boundaries_round_trip(self) -> None:
        # MessagePack supports signed 64-bit and unsigned 64-bit integers.
        # This does not imply JavaScript Number can represent all such values.
        for value in (-(2**63), 2**63 - 1, 2**64 - 1):
            with self.subTest(value=value):
                data = unpack(InvokeResponse(ok=True, data=value))["data"]
                self.assertEqual(data, value)

    def test_json_serialization_matches_messagepack_for_finite_values(self) -> None:
        response = InvokeResponse(ok=True, data={"value": [1, 2.5, None, "文字"]})
        # Both routes must expose the same response shape for JSON-safe values.
        self.assertEqual(json.loads(response.model_dump_json()), unpack(response))

    def test_repeated_encoding_is_consistent_for_same_response(self) -> None:
        response = InvokeResponse(ok=True, data={"a": [1, 2], "b": False})
        self.assertEqual(response.to_bytes(), response.to_bytes())


class TestCommandSerialization(unittest.IsolatedAsyncioTestCase):
    async def test_plain_result_is_not_wrapped_in_an_extra_rpc_envelope(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> str:
            return "hello"

        result = await registry.dispatch(request("handler"))
        self.assertEqual(unpack(result), {"ok": True, "data": "hello"})

    async def test_pydantic_model_result_is_serialized(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> ResultModel:
            return ResultModel(name="values", values=[1, 2, 3])

        result = await registry.dispatch(request("handler"))
        self.assertTrue(result.ok)
        self.assertEqual(unpack(result)["data"], {"name": "values", "values": [1, 2, 3]})

    async def test_nested_dataclasses_are_serialized(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> dict[str, list[Record]]:
            return {"records": [Record("first", 1), Record("second", 2)]}

        result = await registry.dispatch(request("handler"))
        self.assertTrue(result.ok)
        self.assertEqual(
            unpack(result)["data"],
            {"records": [{"name": "first", "count": 1}, {"name": "second", "count": 2}]},
        )

    async def test_enum_decimal_uuid_and_datetime_are_json_compatible(self) -> None:
        registry = CommandRegistry()
        identifier = UUID("12345678-1234-5678-1234-567812345678")
        timestamp = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)

        @registry.command()
        async def handler() -> dict[str, Any]:
            return {
                "status": Status.READY,
                "amount": Decimal("12.340"),
                "id": identifier,
                "timestamp": timestamp,
            }

        result = await registry.dispatch(request("handler"))
        self.assertTrue(result.ok)
        data = unpack(result)["data"]
        self.assertEqual(data["status"], "ready")
        self.assertEqual(data["amount"], "12.340")
        self.assertEqual(data["id"], str(identifier))
        self.assertEqual(
            datetime.fromisoformat(data["timestamp"].replace("Z", "+00:00")),
            timestamp,
        )
        self.assertEqual(json.loads(result.model_dump_json()), unpack(result))

    async def test_tuples_become_json_arrays(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> tuple[int, str]:
            return (42, "answer")

        response = await registry.dispatch(request("handler"))
        self.assertTrue(response.ok)
        self.assertEqual(unpack(response)["data"], [42, "answer"])

    async def test_string_dictionary_keys_are_preserved(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> dict[str, int]:
            return {"001": 1, "02": 2, "Ä": 3}

        response = await registry.dispatch(request("handler"))
        self.assertTrue(response.ok)
        self.assertEqual(unpack(response)["data"], {"001": 1, "02": 2, "Ä": 3})

    async def test_non_string_dictionary_keys_are_normalized(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> dict[int, str]:
            return {1: "one", 2: "two"}

        response = await registry.dispatch(request("handler"))
        self.assertTrue(response.ok)
        self.assertEqual(unpack(response)["data"], {"1": "one", "2": "two"})

    async def test_command_error_remains_serializable(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> None:
            raise CommandException(
                CommandErrorCode.INVALID_PARAMS,
                "Invalid operation",
                {"details": ["first", "second"]},
            )

        response = await registry.dispatch(request("handler"))
        self.assertFalse(response.ok)
        self.assertEqual(
            unpack(response),
            {
                "ok": False,
                "data": {
                    "code": "INVALID_PARAMS",
                    "message": "Invalid operation",
                    "details": {"details": ["first", "second"]},
                },
            },
        )

    async def test_unknown_result_type_becomes_structured_error(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> object:
            return object()

        with self.assertLogs("funcinvoke.command_registry", level="ERROR"):
            response = await registry.dispatch(request("handler"))
        self.assertFalse(response.ok)
        data = unpack(response)["data"]
        self.assertEqual(data["code"], "EXECUTION_ERROR")
        self.assertIsNone(data["details"])

    async def test_invalid_utf8_bytes_become_structured_error(self) -> None:
        registry = CommandRegistry()

        @registry.command()
        def handler() -> bytes:
            return b"\xff"

        with self.assertLogs("funcinvoke.command_registry", level="ERROR"):
            response = await registry.dispatch(request("handler"))
        self.assertFalse(response.ok)
        self.assertEqual(unpack(response)["data"]["code"], "EXECUTION_ERROR")

    @unittest.expectedFailure
    async def test_nonfinite_results_are_rejected_before_transport(self) -> None:
        """Known gap: NaN and infinity are not interoperable JSON numbers."""
        registry = CommandRegistry()

        @registry.command()
        def handler() -> float:
            return math.inf

        response = await registry.dispatch(request("handler"))
        self.assertFalse(response.ok)
        self.assertEqual(unpack(response)["data"]["code"], "EXECUTION_ERROR")

    @unittest.expectedFailure
    async def test_unencodable_integers_fail_before_transport(self) -> None:
        """Known gap: dispatch accepts integers larger than MessagePack supports."""
        registry = CommandRegistry()

        @registry.command()
        def handler() -> int:
            return 2**64

        response = await registry.dispatch(request("handler"))
        self.assertFalse(response.ok)
        self.assertEqual(unpack(response)["data"]["code"], "EXECUTION_ERROR")


if __name__ == "__main__":
    unittest.main()
