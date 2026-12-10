"""Exercise the published directories from outside the checkout."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.package_orca_skill import package_skill
from tests.skills.test_orca_compare import ENERGY_A, ENERGY_B, XYZ_A, XYZ_B, output_excerpt

REPO = Path(__file__).resolve().parents[2]


@pytest.mark.backend
def test_standalone_skill_packages_read_same_evidence(tmp_path):
    fixture = REPO / "tests/fixtures/phase_a/real_water_sp/stdout.out"
    results = []
    for name in ("orca-fast", "orca-teach"):
        bundle = package_skill(name, tmp_path / name / "skills")
        assert (bundle / "SKILL.md").read_bytes() == (REPO / "skills" / name / "SKILL.md").read_bytes()
        for script in ("orca_job.py", "orca_evidence.py", "orca_summary.py", "orca_compare.py"):
            source = REPO / "skills" / "orca-teach" / "scripts" / script
            assert (bundle / "scripts" / script).read_bytes() == source.read_bytes()
        assert (bundle / "references/chemistry.md").is_file()
        assert (bundle / "references/teaching.md").is_file() == (name == "orca-teach")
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


@pytest.mark.backend
@pytest.mark.parametrize("name", ["orca-teach", "orca-fast"])
def test_packaged_compare_runs_outside_checkout(tmp_path, name):
    bundle = package_skill(name, tmp_path / "skills")
    for label, xyz, energy in (("a", XYZ_A, ENERGY_A), ("b", XYZ_B, ENERGY_B)):
        (tmp_path / f"{label}.xyz").write_bytes(xyz.encode())
        (tmp_path / f"{label}.out").write_bytes(output_excerpt(xyz, energy).encode())

    # Run the packaged CLI in a clean interpreter. Replace only the ORCA child process.
    replay = """\
import runpy
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

def launch(argv, *, cwd, stdout, **kwargs):
    stdout.write(Path(Path(cwd).name.lower() + ".out").read_bytes())
    return SimpleNamespace(returncode=0)

sys.argv = sys.argv[1:]
sys.path.insert(0, str(Path(sys.argv[0]).parent))
with patch("subprocess.run", side_effect=launch):
    runpy.run_path(sys.argv[0], run_name="__main__")
"""
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-c", replay, str(bundle / "scripts/orca_job.py"), "compare",
         "--a", "a.xyz", "--b", "b.xyz", "--method", "r2SCAN-3c", "--charge", "0",
         "--mult", "1", "--maxcore-mb", "192", "--cores", "1", "--orca", sys.executable,
         "--out-dir", "jobs"],
        cwd=tmp_path, capture_output=True, check=True, timeout=30,
    )
    assert json.loads(result.stdout)["difference"]["Eh"] == "-0.000950880819"


def test_packaging_preserves_an_existing_install(tmp_path):
    target = tmp_path / "orca-fast"
    target.mkdir()
    marker = target / "SKILL.md"
    marker.write_bytes(b"existing install")
    with pytest.raises(FileExistsError):
        package_skill("orca-fast", tmp_path)
    assert list(target.iterdir()) == [marker]
    assert marker.read_bytes() == b"existing install"
