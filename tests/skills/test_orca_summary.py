"""Replay fixed outputs through both public CLI views without launching ORCA."""

import hashlib
import importlib
import io
import json
import shutil
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = REPO / "skills" / "orca-teach" / "scripts"
FIXTURES = REPO / "tests" / "fixtures"
SP = FIXTURES / "phase_a" / "real_water_sp" / "stdout.out"
OPT = FIXTURES / "phase_b" / "independent" / "methane-opt-reference" / "stdout.out"
FAILED = FIXTURES / "phase_a" / "real_water_scf_limit" / "stdout.out"
# A small artificial diatomic spectrum to exercise all three curvature outcomes.
# The separately recorded replay uses the complete original ORCA spectra.
FREQUENCY_EXCERPT = """THE OPTIMIZATION HAS CONVERGED
FINAL ENERGY EVALUATION AT THE STATIONARY POINT
CARTESIAN COORDINATES (ANGSTROEM)
H 0.0 0.0 0.0
H 0.0 0.0 0.74

SCF CONVERGED AFTER 3 CYCLES
FINAL SINGLE POINT ENERGY -1.000000000000
VIBRATIONAL FREQUENCIES
0: 0.00 cm**-1
1: 0.00 cm**-1
2: 0.00 cm**-1
3: 0.00 cm**-1
4: 0.00 cm**-1
5: 4000.42 cm**-1

IR SPECTRUM
 Mode freq eps Int T**2
 cm**-1 L/(mol*cm) km/mol a.u.
 5: 4000.42 0.0 1.25 0.01
****ORCA TERMINATED NORMALLY****
"""
TD = (REPO / "docs/acceptance/code-as-tools-step7-refreeze-1/evidence/T4/data/artifacts"
      / "artifact_d0c89ec90a204aef904e75fedb2e456b/files/stdout.out")


def invoke(*args):
    with patch.object(sys, "path", [str(SCRIPTS), *sys.path]):
        job = importlib.import_module("orca_job")
        stdout = io.StringIO()
        with io.TextIOWrapper(io.BytesIO(), encoding="utf-8") as stderr:
            with patch.object(sys, "argv", ["orca_job.py", *map(str, args)]):
                with redirect_stdout(stdout), redirect_stderr(stderr):
                    code = job.main()
        return code, json.loads(stdout.getvalue())


def snapshot(directory):
    return {f.name: f.read_bytes() for f in directory.iterdir()}


class SummaryContracts(unittest.TestCase):
    def test_read_is_immutable_and_preserves_evidence_from_success_partial_and_failure(self):
        for fixture, task, passed in [(SP, "sp", True), (OPT, "optfreq", False), (FAILED, "sp", False)]:
            with self.subTest(fixture=fixture), TemporaryDirectory() as temp:
                directory = Path(temp)
                output = directory / "job.out"
                shutil.copyfile(fixture, output)
                before = snapshot(directory)
                args = ("read", "--output", output, "--task", task)
                with patch("subprocess.Popen", side_effect=AssertionError("read launched a process")):
                    full_code, full = invoke(*args)
                    code, summary = invoke(*args, "--summary")
                self.assertEqual(snapshot(directory), before)
                self.assertEqual(code, full_code)
                self.assertEqual(code == 0, passed)
                self.assertTrue(Path(summary["output"]).samefile(output))
                self.assertIsNone(summary["process_exit_code"])
                self.assertEqual(summary["requested_task"], task)
                self.assertEqual(summary["observed_task"], full["observed_task"])
                self.assertEqual(summary["normal_termination"], full["normal_termination"])
                self.assertEqual(summary["missing"], full["missing"])
                for key, value in summary["checks"].items():
                    if key in full["checks"]:
                        self.assertEqual(value, full["checks"][key], key)
                self.assertNotIn("input_echo_lines", json.dumps(summary))
                self.assertNotIn('"atoms": [', json.dumps(summary))
                lines = output.read_text(encoding="utf-8-sig").splitlines()
                for key, citation in summary["evidence"].items():
                    number = citation["line"]
                    self.assertEqual(number, full["evidence"][key]["line"])
                    self.assertEqual(lines[number - 1].strip(), full["evidence"][key]["text"])
                if fixture == SP:
                    value = {"value": "-74.962991615317", "unit": "Eh"}
                    self.assertEqual(full["quantities"]["electronic_energy"], value)
                    self.assertEqual(summary["quantities"]["electronic_energy"]["value"], value["value"])
                    self.assertEqual(summary["quantities"]["electronic_energy"]["unit"], value["unit"])
                    self.assertIn(value["value"], lines[summary["evidence"]["electronic_energy"]["line"] - 1])
                elif fixture == OPT:
                    self.assertTrue(summary["checks"]["optimization_converged"])
                    self.assertFalse(summary["checks"]["frequency_complete"])
                    self.assertIsNone(summary["checks"]["local_minimum"])
                    self.assertIn("CARTESIAN COORDINATES", lines[summary["evidence"]["final_geometry"]["line"] - 1])
                else:
                    self.assertFalse(summary["checks"]["energy_verified"])
                    self.assertNotIn("electronic_energy", summary["quantities"])
                    self.assertIn("SCF NOT CONVERGED", lines[summary["evidence"]["scf_convergence"]["line"] - 1])

    def test_brief_preserves_energy_and_references_the_original_lines(self):
        status, compact = invoke("read", "--output", OPT, "--task", "opt", "--brief")
        self.assertEqual(status, 0)
        self.assertIsNone(compact["process_exit_code"])
        full = invoke("read", "--output", OPT, "--task", "opt")[1]
        self.assertEqual(compact["quantities"]["electronic_energy"], full["quantities"]["electronic_energy"])
        self.assertEqual(compact["quantities"]["final_geometry"]["line"], full["evidence"]["final_geometry"]["line"])
        self.assertEqual(compact["lines"]["electronic_energy"], full["evidence"]["electronic_energy"]["line"])
        self.assertIn(full["evidence"]["normal_termination"]["text"], compact["quotes"])
        self.assertNotIn("atoms", compact["quantities"]["final_geometry"])

    def test_brief_keeps_detailed_diagnostics_for_failed_and_missing_results(self):
        args = ("read", "--output", FAILED, "--task", "sp")
        self.assertEqual(invoke(*args, "--brief"), invoke(*args, "--summary"))
        with TemporaryDirectory() as temp:
            output = Path(temp) / "example.out"
            output.write_text(FREQUENCY_EXCERPT, encoding="utf-8")
            args = ("read", "--output", output, "--task", "optfreq", "--mode", "6")
            self.assertEqual(invoke(*args, "--brief"), invoke(*args, "--summary"))

    def test_frequency_mass_overrides_are_checked_against_native_hessian_and_bound_on_read(self):
        hess = "$atoms\n2\n H 2.01410 0 0 0\n H 1.00783 0 0 1.4\n$end\n"
        with TemporaryDirectory() as temp:
            directory = Path(temp)
            xyz = directory / "h2.xyz"
            xyz.write_text("2\n\nH 0 0 0\nH 0 0 0.74\n", encoding="ascii")
            args = ("run", "--xyz", xyz, "--method", "r2SCAN-3c", "--charge", 0, "--mult", 1,
                    "--task", "optfreq", "--orca", sys.executable, "--mass-u", 1, 2.014101778,
                    "--mass-u", 2, 1.007825032, "--brief")
            for path, content, good in (("good", hess, True), ("missing", None, False),
                                        ("wrong", hess.replace("2.01410", "1.00783"), False)):
                target = directory / path
                def replay(argv, *, cwd, stdout, **kwargs):
                    stdout.write(("Number of atoms ... 2\n"+FREQUENCY_EXCERPT).encode())
                    if content is not None:
                        (Path(cwd) / "job.hess").write_text(content, encoding="ascii")
                    return SimpleNamespace(returncode=0)
                with patch("subprocess.run", side_effect=replay) as launch:
                    code, reply = invoke(*args, "--out-dir", target)
                launch.assert_called_once()
                self.assertEqual(code, 0 if good else 1, reply)
                self.assertIn("H 0.0 0.0 0.0 M 2.014101778", (target / "job.inp").read_text())
                self.assertEqual((target / "input.xyz").read_bytes(), xyz.read_bytes())
                if good:
                    self.assertEqual([a["line"] for a in reply["isotope_mass_evidence"]["atoms"]], [3, 4])
                else:
                    self.assertFalse(reply["checks"]["isotope_masses_verified"])
                    self.assertFalse(reply["answerable"]["requested_quantity"])
                    self.assertTrue(reply["checks"]["optimization_converged"])
                read_args = ("read","--output",target/"job.out","--task","optfreq","--brief")
                self.assertEqual(invoke(*read_args)[0], code)
                if good:
                    with (target/"job.hess").open("a", encoding="ascii") as f:
                        f.write("\n")
                    code, changed = invoke(*read_args)
                    self.assertEqual(code, 1)
                    self.assertIn("does not match the execution receipt", str(changed["missing"]))

    def test_mass_override_requires_valid_unique_atom_and_frequency_template(self):
        with TemporaryDirectory() as temp:
            xyz = Path(temp)/"h2.xyz"
            xyz.write_text("2\n\nH 0 0 0\nH 0 0 0.74\n", encoding="ascii")
            common = ("--xyz", xyz, "--charge", 0, "--mult", 1, "--method", "r2SCAN-3c")
            for task, mass_args in (("freq", (0, 2)), ("freq", (3, 2)), ("freq", (1, 0)),
                                    ("freq", (1, -1)), ("freq", (1, "nan")), ("freq", (1, "inf")),
                                    ("freq", (1, 2, "--mass-u", 1, 2)), ("opt", (1, 2))):
                with self.subTest(task=task, mass=mass_args), self.assertRaises(SystemExit):
                    invoke("run", *common, "--task", task, "--mass-u", *mass_args, "--out-dir", Path(temp)/"new")
            with self.assertRaises(SystemExit):
                invoke("run", "--input", xyz, "--mass-u", 1, 2, "--out-dir", Path(temp)/"new")
            self.assertFalse((Path(temp)/"new").exists())

    def test_failed_scf_with_an_energy_line_does_not_deliver_the_energy(self):
        with TemporaryDirectory() as temp:
            output = Path(temp) / "external.out"
            data = SP.read_bytes().replace(b"SCF CONVERGED AFTER", b"SCF NOT CONVERGED AFTER")
            output.write_bytes(data)
            code, summary = invoke("read", "--output", output, "--task", "sp", "--summary")
            self.assertEqual(code, 1)
            self.assertTrue(summary["normal_termination"])
            self.assertFalse(summary["checks"]["energy_verified"])
            self.assertNotIn("electronic_energy", summary["quantities"])

    def test_ir_selector_preserves_one_mode_units_and_curvature(self):
        for wave, minimum in [("4000.42", True), ("-31.28", False), ("0.00", None)]:
            with self.subTest(wave=wave), TemporaryDirectory() as temp:
                output = Path(temp) / "example.out"
                output.write_text(FREQUENCY_EXCERPT.replace("4000.42", wave), encoding="utf-8")
                args = ("read", "--output", output, "--task", "optfreq")
                full = invoke(*args)[1]["quantities"]
                code, summary = invoke(*args, "--summary", "--mode", 5)
                self.assertEqual(code, 0)
                self.assertIs(summary["checks"]["local_minimum"], minimum)
                self.assertIs(summary["answerable"]["selected_mode"], True)
                frequencies = summary["quantities"]["frequencies"]
                self.assertEqual(frequencies["selected_mode"], full["frequencies"]["rows"][5])
                self.assertEqual(frequencies["unit"], "cm^-1")
                self.assertEqual(frequencies["imaginary_modes"], full["frequencies"]["imaginary_modes"])
                ir = summary["quantities"]["ir_intensity"]
                self.assertEqual(ir["table"], "IR SPECTRUM")
                self.assertEqual(ir["unit"], "km/mol")
                for key, value in full["ir_intensities"]["rows"][0].items():
                    self.assertEqual(ir[key], value)
                self.assertNotIn("rows", frequencies)
                missing = invoke(*args, "--summary", "--mode", 6)[1]
                self.assertFalse(missing["answerable"]["requested_quantity"])
                self.assertNotIn("selected_mode", missing["quantities"]["frequencies"])

    def test_transition_selector_cites_only_the_requested_electric_dipole_row(self):
        args = ("read", "--output", TD, "--task", "tddft")
        full = invoke(*args)[1]
        code, summary = invoke(*args, "--summary", "--root", 2)
        self.assertEqual(code, 0)
        table = summary["quantities"]["singlet_transitions"]
        self.assertEqual(table["selected_root"], full["quantities"]["singlet_transitions"]["rows"][1])
        row = table["selected_root"]
        self.assertEqual((row["energy_eV"], row["wavelength_nm"], row["oscillator_strength"]),
                         (7.464499, 166.1, 0.023781213))
        self.assertEqual(table["oscillator_strength_unit"], "dimensionless")
        self.assertIn("TRANSITION ELECTRIC DIPOLE MOMENTS", table["table"])
        self.assertIn("2-1A", TD.read_text(encoding="utf-8").splitlines()[row["line"] - 1])
        self.assertNotIn("rows", table)
        absent = invoke(*args, "--summary", "--root", 6)[1]
        self.assertFalse(absent["answerable"]["requested_quantity"])
        self.assertNotIn("selected_root", absent["quantities"]["singlet_transitions"])

    def test_runtime_optimization_constraint_keeps_free_minimum_unknown(self):
        with TemporaryDirectory() as temp:
            output = Path(temp) / "constrained.out"
            # ORCA's native optimization diagnostic can survive a missing input echo.
            output.write_text("Imposing constraints:\n" + FREQUENCY_EXCERPT, encoding="utf-8")
            code, summary = invoke("read", "--output", output, "--task", "optfreq", "--summary")
            self.assertEqual(code, 0)
            self.assertTrue(summary["checks"]["optimization_converged"])
            self.assertTrue(summary["checks"]["frequency_complete"])
            self.assertIsNone(summary["checks"]["local_minimum"])
            self.assertFalse(summary["answerable"]["local_minimum"])
            self.assertEqual(summary["evidence"]["constraints"]["line"], 1)

    def test_transition_table_alone_cannot_qualify_an_excited_state(self):
        original = TD.read_text(encoding="utf-8")
        for before, after in [
            ("CONVERGENCE OF ENERGIES REACHED", "DAVIDSON FAILED TO REACH CONVERGENCE"),
            ("CONVERGENCE OF ENERGIES REACHED", ""),
            ("*** DAVIDSON DONE ***", "DAVIDSON FAILED TO REACH CONVERGENCE\n*** DAVIDSON DONE ***"),
            ("TD-DFT EXCITED STATES (SINGLETS)", "TD-DFT EXCITED STATES (TRIPLETS)"),
        ]:
            with self.subTest(after=after), TemporaryDirectory() as temp:
                self.assertEqual(original.count(before), 1)
                output = Path(temp) / "incomplete-td.out"
                output.write_text(original.replace(before, after), encoding="utf-8")
                code, summary = invoke("read", "--output", output, "--task", "tddft", "--summary", "--root", 2)
                self.assertEqual(code, 1)
                self.assertTrue(summary["checks"]["scf_converged"])
                self.assertFalse(summary["checks"]["singlet_transitions_complete"])
                self.assertFalse(summary["answerable"]["selected_root"])
                self.assertNotIn("selected_root", summary["quantities"].get("singlet_transitions", {}))
                if "FAILED" in after:
                    line = summary["evidence"]["response_failure"]["line"]
                    self.assertIn("FAILED", output.read_text(encoding="utf-8").splitlines()[line - 1])

    def test_summary_run_persists_full_receipt_and_read_checks_its_output_binding(self):
        with TemporaryDirectory() as temp:
            directory = Path(temp)
            output_dir = directory / "one"
            source = directory / "water.xyz"
            shutil.copyfile(SP.with_name("geometry.xyz"), source)

            def replay(argv, **kwargs):
                kwargs["stdout"].write(SP.read_bytes())
                return SimpleNamespace(returncode=0)

            with patch("subprocess.run", side_effect=replay) as launch:
                code, summary = invoke("run", "--xyz", source, "--method", "PBE0",
                                       "--basis", "def2-SVP", "--task", "sp", "--charge", 0,
                                       "--mult", 1, "--orca", sys.executable, "--maxcore-mb", 192,
                                       "--out-dir", output_dir, "--summary")
                self.assertEqual(code, 0)
                output = output_dir / "job.out"
                receipt = json.loads(output.with_name("result.json").read_bytes())
                self.assertIn("input_echo_lines", receipt["conditions"])
                self.assertIn("atoms", receipt["quantities"]["evaluated_geometry"])
                self.assertEqual(receipt["output_sha256"], hashlib.sha256(output.read_bytes()).hexdigest())
                self.assertEqual(summary["process_exit_code"], 0)
                args = ("read", "--output", output, "--task", "sp", "--summary")
                self.assertEqual(invoke(*args)[1]["process_exit_code"], 0)
                output.write_bytes(output.read_bytes() + b"\n")
                self.assertIsNone(invoke(*args)[1]["process_exit_code"])
                launch.assert_called_once()


if __name__ == "__main__":
    unittest.main()
