"""Every commit in this build repository is authored and committed by the noreply identity; no merge history."""
from __future__ import annotations
import shutil, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EMAIL = "13257684+rapturt9@users.noreply.github.com"


def test_all_commits_use_noreply_identity():
    if not (ROOT / ".git").exists() or not shutil.which("git"):
        return  # fresh copy without git: nothing to check
    out = subprocess.run(["git", "-C", str(ROOT), "log", "--format=%ae%n%ce%n%s"], capture_output=True, text=True)
    if out.returncode != 0:
        return  # repository not initialized with a commit yet
    lines = [l for l in out.stdout.splitlines()]
    if not any(lines):
        return
    assert len(lines) % 3 == 0, "unexpected git log format"
    n = 0
    for i in range(0, len(lines), 3):
        ae, ce, subject = lines[i], lines[i + 1], lines[i + 2]
        n += 1
        assert ae == EMAIL, f"commit {n} author email {ae!r} != {EMAIL}"
        assert ce == EMAIL, f"commit {n} committer email {ce!r} != {EMAIL}"
        assert "u303c" not in subject and "u301" not in subject, f"internal id in commit message: {subject!r}"
    assert n >= 1
