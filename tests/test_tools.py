import tempfile
import unittest
from pathlib import Path

from rah.tools import ToolError, ToolRegistry, calculate, read_workspace_file


class CalculatorTests(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(calculate("(2 + 3) * 4"), "20")

    def test_rejects_code(self):
        with self.assertRaises(ToolError):
            calculate("__import__('os').system('whoami')")

    def test_rejects_large_exponent(self):
        with self.assertRaises(ToolError):
            calculate("2 ** 100")


class WorkspaceTests(unittest.TestCase):
    def test_reads_file_inside_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "note.txt").write_text("hello", encoding="utf-8")
            self.assertEqual(read_workspace_file(root, "note.txt"), "hello")

    def test_blocks_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "workspace"
            root.mkdir()
            outside = Path(tmp) / "secret.txt"
            outside.write_text("secret", encoding="utf-8")
            with self.assertRaises(ToolError):
                read_workspace_file(root, "../secret.txt")

    def test_registry_rejects_unknown_tool(self):
        with tempfile.TemporaryDirectory() as tmp:
            registry = ToolRegistry(Path(tmp))
            with self.assertRaises(ToolError):
                registry.call("run_shell", {"command": "whoami"})


if __name__ == "__main__":
    unittest.main()
