#!/usr/bin/env python3
"""One-word task runner and Build Standard v1.2.0 auditor for erdos-142-uniform-doubling-k."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

if not __debug__:
    raise SystemExit("Verification requires assertions. Disable Python optimization.")

ROOT = Path(__file__).resolve().parent
VERIFIER = "scripts/verify_suite1.py"
BANNED_R4 = (
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/pull_request_template.md",
    ".github/dependabot.yml",
    "renovate.json",
    ".github/copilot-instructions.md",
    ".github/FUNDING.yml",
)


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_setup() -> None:
    if sys.version_info < (3, 12):
        raise SystemExit("Python 3.12+ is required")
    print(f"Python OK: {sys.version.split()[0]}")
    for tool in ("lake", "lean"):
        loc = shutil.which(tool)
        print(f"{tool}: {loc or 'NOT FOUND ON PATH (required for reproduce)'}")


def cmd_test() -> None:
    run([sys.executable, "-B", "scripts/test_verifier.py"])
    run([sys.executable, "-B", VERIFIER])


def cmd_reproduce() -> None:
    run([sys.executable, "-B", "scripts/test_verifier.py"])
    run([sys.executable, "-B", VERIFIER, "--check-lean"])


def cmd_llms() -> None:
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n")
    std = (ROOT / "docs" / "build-standard.md").read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n")
    (ROOT / "llms-full.txt").write_bytes((agents + "\n\n---\n\n" + std + "\n").encode("utf-8"))
    print("Regenerated llms-full.txt")


def inventory() -> list[str]:
    # A checkout uses the Git index. An extracted archive must be kept clean.
    if (ROOT / ".git").exists():
        data = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        files = set(data.decode("utf-8").rstrip("\0").split("\0"))
    else:
        files = set()
        for directory, dirs, names in ROOT.walk():
            dirs[:] = [d for d in dirs if d not in (".lake", "__pycache__")]
            files.update((directory / n).relative_to(ROOT).as_posix() for n in names)
    return sorted(files - {"SHA256SUMS.txt"})


def cmd_regen_checksums() -> None:
    rows = [f"{sha256_file(ROOT / rel)}  {rel}\n" for rel in inventory()]
    (ROOT / "SHA256SUMS.txt").write_bytes("".join(rows).encode("utf-8"))
    print(f"Wrote SHA256SUMS.txt ({len(rows)} files)")


def cmd_checksums() -> None:
    manifest = ROOT / "SHA256SUMS.txt"
    rows = [ln for ln in manifest.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if [row.partition("  ")[2] for row in rows] != inventory():
        raise SystemExit("FAIL manifest differs from sorted source inventory")
    for ln in rows:
        digest, rel = ln.split("  ", 1)
        p = ROOT / rel
        if not p.is_file():
            raise SystemExit(f"FAIL missing file: {rel}")
        got = sha256_file(p)
        if got != digest:
            raise SystemExit(f"FAIL digest mismatch: {rel} expected {digest} got {got}")
    print(f"PASS SHA256SUMS.txt ({len(rows)} files)")


def cmd_audit() -> None:
    # 1. Single-version consistency
    ver = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", ver), f"Bad VERSION: {ver}"
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert f'version: "{ver}"' in cff, "CITATION.cff version mismatch"
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert re.search(rf"^## \[?v?{re.escape(ver)}\]?", changelog, re.M), "CHANGELOG version mismatch"

    # 2. R4 banned files
    for rel in BANNED_R4:
        assert not (ROOT / rel).exists(), f"R4 banned file present: {rel}"

    # 3. Agent entry points + AGENTS.md < 32 KiB + llms-full.txt parity
    agents_bytes = (ROOT / "AGENTS.md").read_bytes()
    assert len(agents_bytes) < 32768, f"AGENTS.md exceeds 32 KiB: {len(agents_bytes)}"
    assert "@AGENTS.md" in (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    assert "@./AGENTS.md" in (ROOT / "GEMINI.md").read_text(encoding="utf-8")
    assert "alwaysApply: true" in (ROOT / ".cursor" / "rules" / "build-standard.mdc").read_text(encoding="utf-8")
    expected_llms = (
        (ROOT / "AGENTS.md").read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n")
        + "\n\n---\n\n"
        + (ROOT / "docs" / "build-standard.md").read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n")
        + "\n"
    ).encode("utf-8")
    assert (ROOT / "llms-full.txt").read_bytes() == expected_llms, "llms-full.txt out of sync with AGENTS.md + docs/build-standard.md"

    # 4. Playbook v1.3 legal hygiene: no unformed entity assertion
    banned_entity = "0thernes" + " LLC"
    for p in ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts or ".lake" in p.parts:
            continue
        if p.suffix.lower() in (".md", ".tex", ".lean", ".py", ".yaml", ".yml", ".json", ".cff", ".txt"):
            txt = p.read_text(encoding="utf-8", errors="ignore")
            assert banned_entity not in txt, f"Unformed entity found in {p.relative_to(ROOT)}"

    # 5. repo.yaml schema validation (when pyyaml & jsonschema installed)
    try:
        import jsonschema  # type: ignore
        import yaml  # type: ignore

        schema = json.loads((ROOT / "repo-standard.schema.json").read_text(encoding="utf-8"))
        manifest = yaml.safe_load((ROOT / "repo.yaml").read_text(encoding="utf-8"))
        jsonschema.validate(instance=manifest, schema=schema)
        assert len(manifest["items"]) == 90
        print("PASS repo.yaml validated against repo-standard.schema.json (90/90 items)")
    except ImportError:
        print("NOTE pyyaml/jsonschema not installed; skipped JSON Schema validation")

    # 6. Checksums
    cmd_checksums()
    print(f"PASS audit (erdos-142-uniform-doubling-k v{ver})")


RECIPES = {
    "setup": cmd_setup,
    "test": cmd_test,
    "reproduce": cmd_reproduce,
    "audit": cmd_audit,
    "checksums": cmd_checksums,
    "llms": cmd_llms,
    "regen-checksums": cmd_regen_checksums,
}


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in RECIPES:
        print("Available recipes:", ", ".join(RECIPES))
        return 0 if len(sys.argv) == 1 else 2
    RECIPES[sys.argv[1]]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
