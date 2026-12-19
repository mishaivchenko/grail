"""agent-verify.sh must fail (not print OK) when an adopted tool is unavailable."""

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "scripts" / "agent-verify.sh"


def test_gate_fails_when_ruff_missing(tmp_path: Path) -> None:
    # A shim PATH exposing common binaries but NOT ruff simulates a venv-less env.
    shim = tmp_path / "bin"
    shim.mkdir()
    for tool in (
        "bash",
        "git",
        "sh",
        "cat",
        "dirname",
        "pwd",
        "grep",
        "sed",
        "find",
        "python3",
    ):
        resolved = subprocess.run(
            ["command", "-v", tool], capture_output=True, text=True
        )
        target = resolved.stdout.strip()
        if resolved.returncode == 0 and target.startswith("/"):
            os.symlink(target, shim / tool)
    result = subprocess.run(
        ["/bin/bash", str(GATE)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        env={"PATH": str(shim)},
    )
    assert result.returncode != 0
    assert "[agent-verify] OK" not in result.stdout
    assert "missing required tool: ruff" in (result.stdout + result.stderr)
