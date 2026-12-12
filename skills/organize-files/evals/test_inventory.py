"""Run with python3 -B -m unittest discover -s evals from the skill folder."""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import inventory


@unittest.skipUnless(os.open in os.supports_dir_fd and os.listdir in os.supports_fd, "POSIX required")
class InventoryTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        for name in ("a.png", "b.png", "private.txt"):
            (self.root / name).write_bytes(b"same")

    def scan(self, *args, root=None):
        output = io.StringIO()
        with patch.object(sys, "argv", ["inventory.py", str(root or self.root), *args]):
            with redirect_stdout(output):
                inventory.main()
        return {r["path"]: r for r in map(json.loads, output.getvalue().splitlines())}

    def test_filter_before_open(self):
        real_open = os.open
        opened = []

        def observe(name, flags, **kwargs):
            if not flags & os.O_DIRECTORY:
                opened.append(name)
            return real_open(name, flags, **kwargs)

        with patch.object(os, "open", observe), patch.object(os, "supports_dir_fd", {observe}):
            rows = self.scan("--include", "*.png")
            self.assertEqual(opened, ["a.png", "b.png"])
            self.assertEqual(rows["a.png"]["sha256"], rows["b.png"]["sha256"])
            self.assertIn("skipped", rows["private.txt"])
            opened.clear()
            self.scan("--metadata-only")
            self.assertEqual(opened, [])

    def test_linked_ancestor(self):
        (self.root / "sub").mkdir()
        alias = self.root / "alias"
        alias.symlink_to(self.root)
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as result:
            self.scan(root=alias / "sub")
        self.assertEqual(result.exception.code, 2)
        self.assertIn("skipped", self.scan("--recursive")["alias"])

    def test_replacement_before_hash(self):
        path = self.root / "a.png"
        info = path.stat()
        row = dict(path=path.name, **inventory.identity(info))
        replacement = self.root / "new"
        replacement.write_bytes(b"diff")
        os.utime(replacement, ns=(info.st_atime_ns, info.st_mtime_ns))
        replacement.replace(path)
        with inventory.directory(None, self.root.parts) as root:
            with self.assertRaisesRegex(OSError, "changed before hashing"):
                inventory.hash_file(root, row)
        self.assertEqual(path.read_bytes(), b"diff")
