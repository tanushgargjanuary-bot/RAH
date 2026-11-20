"""Ollama chat API adapter using only the Python standard library."""

from __future__ import annotations

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from typing import Any


class ModelError(RuntimeError):
    """Raised when the model endpoint cannot complete a request."""


class OllamaChat:
    def __init__(self, model: str, host: str | None = None, timeout: int = 120):
        self.model = model
        self.host = (host or os.getenv("OLLAMA_HOST", "http://localhost:11434")).rstrip("/")
        self.timeout = timeout

    def chat(self, messages: list[dict[str, Any]],
             tools: list[dict[str, Any]]) -> dict[str, Any]:
        payload = json.dumps({
            "model": self.model,
            "messages": messages,
            "tools": tools,
            "stream": False,
        }).encode("utf-8")
        request = Request(
            f"{self.host}/api/chat",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise ModelError(f"Ollama request failed: {exc}") from exc
        message = data.get("message")
        if not isinstance(message, dict):
            raise ModelError("Ollama returned an invalid response.")
        return message
