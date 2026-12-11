import os, subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_order(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            a = root / "a"
            b = root / "b"
            a.mkdir(); b.mkdir()
            (a / "tool.cmd").write_text("@echo a\n", encoding="utf-8")
            (b / "tool.cmd").write_text("@echo b\n", encoding="utf-8")
            env = os.environ.copy()
            env["PATH"] = str(a) + os.pathsep + str(b)
            r = subprocess.run([sys.executable, "which-win.py", "tool"], capture_output=True, text=True, cwd=Path(__file__).parent, env=env)
        self.assertEqual(r.returncode, 0)
        self.assertIn("runs: ", r.stdout)
        self.assertLess(r.stdout.find(str(a)), r.stdout.find(str(b)))

if __name__ == "__main__":
    unittest.main()
