from pathlib import Path

import json
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "check_environment.py"


class EnvironmentScriptTests(unittest.TestCase):
    def test_script_emits_valid_environment_json(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            check=False,
            capture_output=True,
            text=True,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertTrue(payload["supported_python"])
        self.assertTrue(payload["python_version"])
        self.assertTrue(payload["python_implementation"])
        self.assertTrue(payload["platform"])


if __name__ == "__main__":
    unittest.main()
