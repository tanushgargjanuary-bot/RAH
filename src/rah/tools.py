"""Small, explicitly registered tools. No shell or unrestricted writes."""

from __future__ import annotations

import ast
import operator
from pathlib import Path
from typing import Any, Callable


class ToolError(ValueError):
    """Raised when a tool request is invalid or unsafe."""


_BIN_OPS: dict[type[ast.operator], Callable[[Any, Any], Any]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPS: dict[type[ast.unaryop], Callable[[Any], Any]] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _eval_node(node: ast.AST) -> int | float:
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
        left, right = _eval_node(node.left), _eval_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 8:
            raise ToolError("Exponent magnitude is limited to 8.")
        result = _BIN_OPS[type(node.op)](left, right)
        if abs(result) > 10**15:
            raise ToolError("Result is too large.")
        return result
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return _UNARY_OPS[type(node.op)](_eval_node(node.operand))
    raise ToolError("Only basic arithmetic is allowed.")


def calculate(expression: str) -> str:
    """Evaluate basic arithmetic without executing Python code."""
    if len(expression) > 200:
        raise ToolError("Expression is too long.")
    try:
        tree = ast.parse(expression, mode="eval")
        return str(_eval_node(tree.body))
    except (SyntaxError, ZeroDivisionError, OverflowError) as exc:
        raise ToolError(f"Invalid arithmetic expression: {exc}") from exc


def _safe_path(root: Path, relative: str) -> Path:
    base = root.resolve()
    target = (base / relative).resolve()
    if target != base and base not in target.parents:
        raise ToolError("Path is outside the workspace.")
    return target


def list_workspace(root: Path, relative: str = ".") -> str:
    """List one workspace directory. Hidden entries are omitted."""
    target = _safe_path(root, relative)
    if not target.is_dir():
        raise ToolError("Directory does not exist.")
    names = sorted(p.name + ("/" if p.is_dir() else "") for p in target.iterdir()
                   if not p.name.startswith("."))
    return "\n".join(names) if names else "(empty)"


def read_workspace_file(root: Path, relative: str) -> str:
    """Read a UTF-8 text file inside the workspace."""
    target = _safe_path(root, relative)
    if not target.is_file():
        raise ToolError("File does not exist.")
    if target.stat().st_size > 50_000:
        raise ToolError("File exceeds the 50 KB read limit.")
    try:
        return target.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ToolError("File is not UTF-8 text.") from exc


class ToolRegistry:
    """Registry for the tools exposed to the model."""

    def __init__(self, workspace: Path):
        self.workspace = workspace.resolve()
        self._handlers = {
            "calculate": lambda args: calculate(args["expression"]),
            "list_workspace": lambda args: list_workspace(
                self.workspace, args.get("path", ".")
            ),
            "read_workspace_file": lambda args: read_workspace_file(
                self.workspace, args["path"]
            ),
        }

    def schemas(self) -> list[dict[str, Any]]:
        return [
            {"type": "function", "function": {
                "name": "calculate",
                "description": "Evaluate a basic arithmetic expression.",
                "parameters": {"type": "object", "properties": {
                    "expression": {"type": "string"}},
                    "required": ["expression"]}}},
            {"type": "function", "function": {
                "name": "list_workspace",
                "description": "List files in the project workspace.",
                "parameters": {"type": "object", "properties": {
                    "path": {"type": "string"}},
                    "required": []}}},
            {"type": "function", "function": {
                "name": "read_workspace_file",
                "description": "Read a UTF-8 text file in the project workspace.",
                "parameters": {"type": "object", "properties": {
                    "path": {"type": "string"}},
                    "required": ["path"]}}},
        ]

    def call(self, name: str, arguments: dict[str, Any]) -> str:
        handler = self._handlers.get(name)
        if handler is None:
            raise ToolError(f"Unknown tool: {name}")
        try:
            return str(handler(arguments))
        except (KeyError, TypeError) as exc:
            raise ToolError(f"Invalid arguments for {name}.") from exc
