import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HELLO_PY = ROOT / "hello.py"


class TestHelloCLI(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(HELLO_PY), *args],
            capture_output=True,
            text=True,
            check=True,
        )

    def test_default_greeting(self) -> None:
        res = self.run_cli("--no-banner")
        self.assertIn("Hello, World!", res.stdout)
        # Non-TTY output should not leak ANSI escape codes
        self.assertNotIn("\033[", res.stdout)

    def test_chinese_custom_name(self) -> None:
        res = self.run_cli("--lang", "zh", "--name", "Gemini", "--no-banner")
        self.assertIn("你好，Gemini！", res.stdout)
        self.assertIn("中文 (zh)", res.stdout)

    def test_all_languages(self) -> None:
        res = self.run_cli("--all", "--no-banner")
        for code in ("en", "zh", "ja", "ko", "fr", "es", "de"):
            self.assertIn(f"[{code}]", res.stdout)

    def test_random_language(self) -> None:
        res = self.run_cli("--random", "--name", "Antigravity", "--no-banner")
        self.assertIn("Antigravity", res.stdout)


if __name__ == "__main__":
    unittest.main()
