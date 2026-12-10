"""Exercise the published directories from outside the checkout."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.package_orca_skill import package_skill

REPO = Path(__file__).resolve().parents[2]


@pytest.mark.backend
def test_standalone_skill_packages_read_same_evidence(tmp_path):
    fixture = REPO / "tests/fixtures/phase_a/real_water_sp/stdout.out"
    results = []
    for name in ("orca-fast", "auto-orca"):
        bundle = package_skill(name, tmp_path / name / "skills")
        assert (bundle / "SKILL.md").read_bytes() == (REPO / "skills" / name / "SKILL.md").read_bytes()
        for script in ("orca_job.py", "orca_evidence.py", "orca_summary.py"):
            source = REPO / "skills" / "auto-orca" / "scripts" / script
            assert (bundle / "scripts" / script).read_bytes() == source.read_bytes()
        assert (bundle / "references/chemistry.md").is_file()
        result = subprocess.run(
            [sys.executable, "-E", "-B", str(bundle / "scripts/orca_job.py"), "read",
             "--output", str(fixture), "--task", "sp", "--summary"],
            cwd=tmp_path, capture_output=True, check=True, timeout=30,
        )
        results.append(json.loads(result.stdout))
    assert results[0] == results[1]
    assert results[0]["checks"]["task_verified"] is True
    assert results[0]["quantities"]["electronic_energy"] == {
        "value": "-74.962991615317", "unit": "Eh",
    }


def test_packaging_preserves_an_existing_install(tmp_path):
    target = tmp_path / "orca-fast"
    target.mkdir()
    marker = target / "SKILL.md"
    marker.write_bytes(b"existing install")
    with pytest.raises(FileExistsError):
        package_skill("orca-fast", tmp_path)
    assert list(target.iterdir()) == [marker]
    assert marker.read_bytes() == b"existing install"
