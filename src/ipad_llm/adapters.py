"""Streaming adapters for supported dataset record shapes.

Adapters transform source-specific JSONL rows into the small canonical mapping
consumed by CorpusRecord. They do not acquire data or decide licence approval.
"""

from __future__ import annotations

from collections.abc import Iterator, Mapping
from pathlib import Path
from typing import Protocol, runtime_checkable

from ipad_llm.datasets import DatasetError, iter_jsonl


@runtime_checkable
class DatasetAdapter(Protocol):
    name: str

    def iter_records(self, path: str | Path) -> Iterator[dict[str, object]]:
        """Yield canonical record mappings without materialising the source."""


class TextJSONLAdapter:
    """Adapter for JSONL rows containing id and text/content."""

    name = "text-jsonl-v1"

    def iter_records(self, path: str | Path) -> Iterator[dict[str, object]]:
        for row in iter_jsonl(path):
            if not isinstance(row.get("text", row.get("content")), str):
                raise DatasetError("Text JSONL row requires a string text/content field")
            yield row


class MessagesJSONLAdapter:
    """Adapter for chat datasets whose rows contain a messages array."""

    name = "messages-jsonl-v1"

    def iter_records(self, path: str | Path) -> Iterator[dict[str, object]]:
        for row in iter_jsonl(path):
            messages = row.get("messages")
            if not isinstance(messages, list) or not messages:
                raise DatasetError("Conversation JSONL row requires a non-empty messages array")
            canonical_messages: list[dict[str, str]] = []
            for message in messages:
                if not isinstance(message, Mapping):
                    raise DatasetError("Conversation message must be an object")
                role = message.get("role", message.get("from"))
                content = message.get("content", message.get("value"))
                if not isinstance(role, str) or not isinstance(content, str):
                    raise DatasetError("Conversation message requires string role and content")
                canonical_messages.append({"role": role, "content": content})
            canonical = dict(row)
            canonical["messages"] = canonical_messages
            yield canonical


class DatasetAdapterRegistry:
    """Small explicit registry; unsupported formats fail instead of guessing."""

    def __init__(self) -> None:
        self._adapters: dict[str, DatasetAdapter] = {
            TextJSONLAdapter.name: TextJSONLAdapter(),
            MessagesJSONLAdapter.name: MessagesJSONLAdapter(),
        }

    def get(self, name: str) -> DatasetAdapter:
        try:
            return self._adapters[name]
        except KeyError as error:
            raise DatasetError(f"Unsupported dataset adapter: {name}") from error

    def names(self) -> tuple[str, ...]:
        return tuple(sorted(self._adapters))


DEFAULT_ADAPTERS = DatasetAdapterRegistry()
