"""The verification preflight must fail loudly on a missing tool."""

import subprocess
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "require-tools.sh"
BASH = "/bin/bash"


def _run(args: list[str], path: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [BASH, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        env={"PATH": path},
    )


def test_passes_when_tool_present() -> None:
    result = _run(["sh"], "/usr/bin:/bin")
    assert result.returncode == 0, result.stderr


def test_fails_when_tool_missing() -> None:
    result = _run(["definitely-not-a-real-tool"], "/nonexistent")
    assert result.returncode == 1
    assert "missing required tool: definitely-not-a-real-tool" in (
        result.stdout + result.stderr
    )
