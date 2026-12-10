"""Exercise the compare CLI using fixed synthetic ORCA outputs, with no scientific process."""

import importlib
import io
import json
import sys
from contextlib import redirect_stderr, redirect_stdout
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from tests.skills.test_orca_summary import SCRIPTS, invoke

# Same composition, different geometries and element order. ORCA prints Å to six places.
XYZ_A = "3\nwater A, units=angstrom\nO 0 0 0\nH 0.96000043 0 0\nH 0 0.94 0\n"
XYZ_B = "3\nwater B, units=angstrom\nH 0 0.95 0\nO 0 0 0\nH 1.01 0 0\n"
ENERGY_A = "-1000.111111111113"
ENERGY_B = "-1000.112061991932"


def output_excerpt(xyz, energy):
    atoms = xyz.splitlines()[2:]
    cartesian = []
    for atom in atoms:
        symbol, *coords = atom.split()
        cartesian.append(symbol + " " + " ".join(f"{float(n):.6f}" for n in coords))
    lines = [
        "Program Version 6.1.1", "INPUT FILE", "|  1> ! r2SCAN-3c SP",
        "|  2> %maxcore 192", "|  3> * xyz 0 1",
        *[f"| {n:2}> {atom}" for n, atom in enumerate(atoms, 4)], "|  7> *",
        "Number of atoms .... 3", "Total Charge Charge .... 0", "Multiplicity Mult .... 1",
        "CARTESIAN COORDINATES (ANGSTROEM)", "-------------------", *cartesian, "",
        "SCF CONVERGED AFTER 5 CYCLES", f"FINAL SINGLE POINT ENERGY {energy}",
        "****ORCA TERMINATED NORMALLY****",
    ]
    return "\n".join(lines) + "\n"


@pytest.fixture
def compare_args(tmp_path):
    a, b = tmp_path / "a.xyz", tmp_path / "b.xyz"
    a.write_bytes(XYZ_A.encode())
    b.write_bytes(XYZ_B.encode())
    return ("compare", "--a", a, "--b", b, "--method", "r2SCAN-3c", "--charge", 0, "--mult", 1,
            "--cores", 1, "--maxcore-mb", 192, "--orca", sys.executable, "--out-dir", tmp_path / "pair")


def invoke_text(*args):
    stdout = io.StringIO()
    with patch.object(sys, "path", [str(SCRIPTS), *sys.path]):
        job = importlib.import_module("orca_job")
        with io.TextIOWrapper(io.BytesIO(), encoding="utf-8") as stderr:
            with patch.object(sys, "argv", ["orca_job.py", *map(str, args)]), redirect_stdout(stdout), redirect_stderr(stderr):
                code = job.main()
    return code, stdout.getvalue()


def compare_with_outputs(args, *outputs):
    pending = iter(outputs)
    attempts = []

    def launch(argv, *, cwd, stdout, **kwargs):
        assert argv[1:] == ["job.inp"]
        attempts.append(Path(cwd))
        output = next(pending)
        if isinstance(output, OSError):
            raise output
        stdout.write(output.encode())
        return SimpleNamespace(returncode=0)

    summary = "--summary" in args
    with patch("subprocess.run", side_effect=launch):
        code, result = (invoke_text if summary else invoke)(*args)
    report = attempts[0].parent / "comparison.json"
    if not summary:
        assert json.loads(report.read_bytes()) == result
    return code, result, attempts


def test_pair_uses_decimal_direction_and_binds_each_output(compare_args, tmp_path):
    code, result, attempts = compare_with_outputs(
        compare_args, output_excerpt(XYZ_A, ENERGY_A), output_excerpt(XYZ_B, ENERGY_B),
    )
    assert code == 0
    assert result["verified"] is True
    assert result["direction"] == "E(B)-E(A)"
    assert Decimal(result["difference"]["Eh"]) == Decimal("-0.000950880819")
    assert abs(Decimal(result["difference"]["kJ/mol"]) - Decimal("-2.496537248")) < Decimal("1e-7")
    assert attempts == [tmp_path / "pair/A", tmp_path / "pair/B"]
    for label, energy, xyz in (("A", ENERGY_A, XYZ_A), ("B", ENERGY_B, XYZ_B)):
        member = result["members"][label]
        job_dir = tmp_path / "pair" / label
        assert Path(member["source"]).samefile(tmp_path / f"{label.lower()}.xyz")
        assert Path(member["output"]).samefile(job_dir / "job.out")
        assert (job_dir / "input.xyz").read_bytes() == xyz.encode()
        assert member["energy"] == {"value": energy, "unit": "Eh"}
        assert member["checks"]["geometry_matches_source"] is True
        assert member["checks"]["normal_termination"] is True
        lines = (job_dir / "job.out").read_text(encoding="ascii").splitlines()
        for evidence, text in (("electronic_energy", energy), ("normal_termination", "TERMINATED NORMALLY"),
                               ("scf_convergence", "SCF CONVERGED")):
            assert text in lines[member["evidence"][evidence]["line"] - 1]
        assert json.loads((job_dir / "result.json").read_bytes())["checks"]["task_verified"] is True


@pytest.mark.parametrize("bad_xyz", [
    XYZ_B.replace("H 0 0.95", "F 0 0.95"),  # Different composition, still a valid singlet
    XYZ_B.replace("0.95", "NaN"),
])
def test_rejects_invalid_second_member_before_start(compare_args, tmp_path, bad_xyz):
    (tmp_path / "b.xyz").write_bytes(bad_xyz.encode())
    with patch("subprocess.run") as launch, pytest.raises(SystemExit) as error:
        invoke(*compare_args)
    assert error.value.code == 2
    launch.assert_not_called()


def test_does_not_reuse_or_replace_existing_directory(compare_args, tmp_path):
    pair = tmp_path / "pair"
    pair.mkdir()
    marker = pair / "original.out"
    marker.write_bytes(b"historical evidence")
    with patch("subprocess.run") as launch, pytest.raises(SystemExit) as error:
        invoke(*compare_args)
    assert error.value.code == 2
    launch.assert_not_called()
    assert list(pair.iterdir()) == [marker]
    assert marker.read_bytes() == b"historical evidence"


@pytest.mark.parametrize(("original", "mismatch", "check"), [
    ("H 0.000000 0.950000", "H 0.000000 0.945000", "geometry_matches_source"),
    ("Total Charge Charge .... 0", "Total Charge Charge .... 1", "charge_matches"),
    ("Multiplicity Mult .... 1", "Multiplicity Mult .... 3", "multiplicity_matches"),
    ("! r2SCAN-3c SP", "! PBE0 def2-SVP SP", "keywords_match"),
])
def test_mismatched_b_preserves_a_and_withholds_difference(compare_args, tmp_path, original, mismatch, check):
    wrong = output_excerpt(XYZ_B, ENERGY_B).replace(original, mismatch)
    code, result, attempts = compare_with_outputs(compare_args, output_excerpt(XYZ_A, ENERGY_A), wrong)
    assert code == 1
    assert len(attempts) == 2
    assert result["verified"] is False
    assert result["difference"] is None
    assert result["members"]["A"]["energy"]["value"] == ENERGY_A
    b = result["members"]["B"]
    assert b["checks"][check] is False
    assert not b.get("energy")
    assert b["missing"]
    assert (tmp_path / "pair/B/job.out").read_bytes() == wrong.encode()


def test_failed_a_with_energy_line_stops_before_b(compare_args, tmp_path):
    failed = output_excerpt(XYZ_A, ENERGY_A).replace("SCF CONVERGED", "SCF NOT CONVERGED")
    code, result, attempts = compare_with_outputs(compare_args, failed)
    assert code == 1
    assert attempts == [tmp_path / "pair/A"]
    assert result["difference"] is None
    assert result["members"]["B"]["status"] == "not_started"
    a = result["members"]["A"]
    assert not a.get("energy")
    assert a["checks"]["scf_converged"] is False
    assert a["missing"]
    assert (tmp_path / "pair/A/job.out").read_bytes() == failed.encode()
    assert (tmp_path / "pair/A/result.json").is_file()


def test_second_launch_error_leaves_a_result_and_b_diagnostic(compare_args):
    code, result, attempts = compare_with_outputs(compare_args, output_excerpt(XYZ_A, ENERGY_A),
                                                  OSError("runtime unavailable during second launch"))
    assert code == 1
    assert [path.name for path in attempts] == ["A", "B"]
    assert result["members"]["A"]["energy"]["value"] == ENERGY_A
    b = result["members"]["B"]
    assert b["process_exit_code"] is None
    assert b["diagnostics"]["launch_error"] == "runtime unavailable during second launch"
    assert not b.get("energy")
    assert result["difference"] is None


def test_summary_quotes_each_original_line_and_locates_the_receipts(compare_args, tmp_path):
    code, text, attempts = compare_with_outputs(
        (*compare_args, "--summary"), output_excerpt(XYZ_A, ENERGY_A), output_excerpt(XYZ_B, ENERGY_B),
    )
    assert code == 0 and len(attempts) == 2
    assert "E(B)-E(A) = -0.000950880819 Eh" in text
    report = json.loads((tmp_path / "pair/comparison.json").read_bytes())
    assert report["comparison_file"] in text
    for label in ("A", "B"):
        member = report["members"][label]
        for key in ("source", "input", "output", "result"):
            assert Path(member[key]).is_file() and member[key] in text
        actual = Path(member["output"]).read_text().splitlines()
        for key in ("scf_convergence", "electronic_energy", "normal_termination"):
            row = member["evidence"][key]
            assert row["text"] == actual[row["line"] - 1].strip()
            assert f"L{row['line']} {row['text']}" in text
        inp = Path(member["input"]).read_text().splitlines()
        for row in member["input_evidence"]:
            assert row["text"] == inp[row["line"] - 1]
            assert row["text"] in text


def test_failure_report_quotes_scf_failure_and_withholds_raw_failed_energy(compare_args):
    excerpt = output_excerpt(XYZ_A, ENERGY_A).replace("SCF CONVERGED", "SCF NOT CONVERGED")
    code, text, attempts = compare_with_outputs((*compare_args, "--summary"), excerpt)
    assert code == 1 and len(attempts) == 1
    assert "SCF NOT CONVERGED AFTER 5 CYCLES" in text
    assert "not_started" in text and "unavailable" in text
    assert ENERGY_A not in text
