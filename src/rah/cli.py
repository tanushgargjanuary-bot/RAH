"""Command-line entry point."""

from __future__ import annotations

import argparse
from pathlib import Path

from rah.agent import Agent
from rah.model import OllamaChat, ModelError
from rah.tools import ToolRegistry


def main() -> None:
    parser = argparse.ArgumentParser(description="RAH — Recursive Agent Harness")
    parser.add_argument("prompt", nargs="*", help="Task for the agent")
    parser.add_argument("--model", default="qwen3:4b", help="Ollama model name")
    parser.add_argument("--workspace", default=".", help="Workspace for read-only tools")
    parser.add_argument("--max-steps", type=int, default=6)
    args = parser.parse_args()

    prompt = " ".join(args.prompt).strip()
    if not prompt:
        prompt = input("You: ").strip()
    if not prompt:
        parser.error("Provide a prompt.")

    agent = Agent(
        OllamaChat(args.model),
        ToolRegistry(Path(args.workspace)),
        max_steps=args.max_steps,
    )
    try:
        print(agent.run(prompt))
    except ModelError as exc:
        parser.exit(1, f"RAH: {exc}\n")


if __name__ == "__main__":
    main()
