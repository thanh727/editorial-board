import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PACKAGE = Path(__file__).resolve().parents[1] / "plugins/editorial-board"
SCRIPT = PACKAGE / "shared/editorial.py"


class EditorialTest(unittest.TestCase):
    def test_all_six_operations_in_both_modes(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            for mode, skill in (("single","editorial-editor"), ("board","editorial-board")):
                for operation in ("compose","complete","revise","edit","review","respond"):
                    with self.subTest(mode=mode,operation=operation):
                        request = root / "request.json"
                        request.write_text(json.dumps({"mode":mode, "operation":operation, "sources":[]}))
                        result = subprocess.check_output([sys.executable,str(SCRIPT),str(request),"--workspace",path])
                        self.assertEqual(json.loads(result)["operation"], operation)
                        self.assertEqual(json.loads(result)["mode"], mode)
                        self.assertIn(operation, (PACKAGE / f"skills/{skill}/SKILL.md").read_text())

    def test_resume_preserves_findings_and_rejects_stale_source(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            source = root / "brief.txt"
            source.write_text("version one")
            request = root / "request.json"
            request.write_text(json.dumps({"operation":"revise",
                "sources":[{"path":source.name,"sha256":hashlib.sha256(source.read_bytes()).hexdigest()}],
                "open_findings":["F-1","F-2"]}))
            command = [sys.executable,str(SCRIPT),str(request),"--workspace",path]
            self.assertEqual(json.loads(subprocess.check_output(command))["open_findings"],["F-1","F-2"])
            source.write_text("version two")
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn("source revision changed",result.stderr)
