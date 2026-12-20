"""Negative tests for the verification harness. No Lean installation needed."""
# SPDX-License-Identifier: Apache-2.0
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import verify_suite1 as verify

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import tasks


class VerifierTests(unittest.TestCase):
    def test_diagnostics(self):
        for name, (line, column, data) in verify.EXPECTED.items():
            message = dict(severity="error", isSilent=False, fileName="Falsify/" + name,
                           pos=dict(line=line, column=column), data=data)

            def sample(status=1, extra="", stderr="", **updates):
                return subprocess.CompletedProcess([], status, json.dumps(message | updates) + extra, stderr)

            verify.check_failure(name, sample())
            for bad in (sample(0), sample(2), sample(stderr="panic"), sample(extra=json.dumps(message)),
                        sample(data="unknown module prefix"), sample(fileName="Other.lean"),
                        sample(pos=dict(line=line + 1, column=column)), sample(severity="warning")):
                with self.subTest(name=name, error=bad):
                    with self.assertRaises((AssertionError, ValueError)):
                        verify.check_failure(name, bad)

    def test_reports(self):
        text = (ROOT / "AXIOMS.txt").read_text(encoding="utf-8")
        verify.check_reports(ROOT, text)
        for bad in ("", text.partition("\n")[2], text + text,
                    text.replace("Quot.sound", "sorryAx"), text.replace("propext", "extra")):
            with self.assertRaises(AssertionError):
                verify.check_reports(ROOT, bad)

    def test_statement_drift(self):
        verify.check_sources(ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            for file in [*ROOT.glob("Falsify/*.lean"), ROOT / "scripts/Refutations.lean",
                         ROOT / "PalomarChallenge.lean", ROOT / "PalomarSolution.lean"]:
                dest = base / file.relative_to(ROOT)
                dest.parent.mkdir(exist_ok=True)
                dest.write_bytes(file.read_bytes())
            for path, old, new in [
                ("PalomarSolution.lean", b"17 *", b"18 *"),
                ("Falsify/BadMonotonicity.lean", b"4 = 4", b"4 = 3"),
                ("scripts/Refutations.lean", b"4 = 4", b"4 = 3"),
            ]:
                file = base / path
                before = file.read_bytes()
                self.assertIn(old, before)
                file.write_bytes(before.replace(old, new))
                with self.assertRaises(AssertionError):
                    verify.check_sources(base)
                file.write_bytes(before)
            (base / "Falsify/BadGap.lean").unlink()
            with self.assertRaises(AssertionError):
                verify.check_sources(base)

    def test_manifest(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(tasks, "ROOT", Path(tmp)):
            doc = Path(tmp) / "document.txt"
            doc.write_bytes(b"test\n")
            tasks.cmd_regen_checksums()
            tasks.cmd_checksums()
            file = Path(tmp) / "SHA256SUMS.txt"
            before = file.read_bytes()
            for mutant in (b"", before + before, before.replace(b"document", b"unknown")):
                file.write_bytes(mutant)
                with self.assertRaises(SystemExit):
                    tasks.cmd_checksums()
            file.write_bytes(before)
            doc.write_bytes(b"changed\n")
            with self.assertRaises(SystemExit):
                tasks.cmd_checksums()

    def test_optimized_python_fails_closed(self):
        for path, arg in [("tasks.py", "test"), ("scripts/verify_suite1.py", "--check-lean")]:
            run = subprocess.run([sys.executable, "-B", "-O", path, arg], cwd=ROOT,
                                 capture_output=True, timeout=30)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn(b"requires assertions", run.stderr)


if __name__ == "__main__":
    unittest.main()
