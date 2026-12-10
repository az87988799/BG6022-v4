"""Project the shared ORCA parser's checks and source locations into a short CLI reply."""

from pathlib import Path


def compact_summary(summary: dict, result: dict) -> dict:
    """Keep routine evidence short, retaining the detailed summary for incomplete checks."""
    if (not summary["checks"]["task_verified"] or not summary["answerable"]["requested_quantity"]
            or summary["missing"] or "diagnostics" in summary or "constraint_note" in summary
            or "launch_error" in summary):
        return summary

    conditions = summary["conditions"]
    quantities = dict(summary["quantities"])
    if summary["checks"]["energy_verified"]:
        quantities["electronic_energy"] = result["quantities"]["electronic_energy"]
    compact = {
        "output": summary["output"],
        "observed_task": summary["observed_task"],
        "process_exit_code": summary["process_exit_code"],
        "keywords": conditions["input_keywords"],
        "conditions": {key: value for key, value in conditions["observed"].items()
                       if value is not None and key != "scf_maxiter"},
        "quantities": quantities,
        "lines": {key: value["line"] for key, value in summary["evidence"].items()},
        "quotes": [result["evidence"][key]["text"] for key in
                   ("scf_convergence", "opt_convergence", "normal_termination") if key in summary["evidence"]],
    }
    if "local_minimum" in summary["checks"]:
        compact["local_minimum"] = summary["checks"]["local_minimum"]
    if "isotope_mass_evidence" in summary:
        evidence = summary["isotope_mass_evidence"]
        compact["isotope_mass_evidence"] = {"file": evidence["file"], "atoms": evidence["atoms"]}
    return compact


def summarize(result: dict, output: Path, mode: int | None = None, root: int | None = None) -> dict:
    task = result["requested_task"]
    checks = result["checks"]
    source = result["evidence"]
    full = result["quantities"]
    conditions = result["conditions"]
    missing = list(result["missing"])
    quantities = {}
    answerable = {"requested_quantity": checks["task_verified"]}
    relevant_checks = ["single_job_scope", "scf_converged", "energy_verified", "task_verified"]
    locations = {"normal_termination", "input", "keywords", "charge", "multiplicity", "solvent",
                 "scf_convergence", "electronic_energy"}

    if task == "sp" and checks["task_verified"]:
        quantities["electronic_energy"] = full["electronic_energy"]
        locations.add("evaluated_geometry")
    if task in ("opt", "optfreq") or result["observed_task"] in ("opt", "optfreq"):
        relevant_checks.append("optimization_converged")
        locations.update(("opt_convergence", "opt_failure", "constraints", "final_geometry"))
        if checks["optimization_converged"]:
            geom = full["final_geometry"]
            quantities["final_geometry"] = {"unit": geom["unit"], "line": geom["line"],
                                            "atom_count": len(geom["atoms"])}
        answerable["optimization_convergence"] = checks["optimization_converged"] or (
            checks["single_job_scope"] and "opt_failure" in source)

    masses_verified = checks.get("isotope_masses_verified", True)
    if task in ("freq", "optfreq") and masses_verified:
        relevant_checks.extend(("frequency_complete", "local_minimum"))
        answerable["local_minimum"] = checks["local_minimum"] is not None
        locations.update(("freq", "ir", "evaluated_geometry", "constraints"))
        wave = full.get("frequencies")
        if wave:
            brief = {k: wave[k] for k in ("unit", "rigid_mode_count", "expected_internal_modes", "scale_factor")}
            brief.update(table="VIBRATIONAL FREQUENCIES", rows_read=len(wave["rows"]))
            if checks["frequency_complete"]:
                brief["imaginary_modes"] = wave["imaginary_modes"]
            quantities["frequencies"] = brief
        if mode is not None:
            answerable["selected_mode"] = False
            if checks["frequency_complete"] and mode < len(wave["rows"]):
                quantities["frequencies"]["selected_mode"] = wave["rows"][mode]
                answerable["selected_mode"] = True
                ir = full.get("ir_intensities", {})
                matches = [row for row in ir.get("rows", []) if row["mode"] == mode]
                if len(matches) == 1:
                    quantities["ir_intensity"] = dict(matches[0], unit=ir["unit"], table="IR SPECTRUM")
                else:
                    missing.append(f"No unique IR intensity was verified for mode {mode}.")
            else:
                missing.append(f"Mode {mode} was not verified in a complete frequency table.")
            answerable["requested_quantity"] = answerable["selected_mode"]

    if task == "tddft":
        relevant_checks.extend(("response_converged", "singlet_roots_verified", "singlet_transitions_complete"))
        locations.update(("transitions", "tda", "roots", "evaluated_geometry", "response_module",
                          "response_solver", "response_convergence", "singlet_states"))
        rows = full.get("singlet_transitions", {}).get("rows", [])
        if "transitions" in source:
            brief = {"table": source["transitions"]["text"], "rows_read": result.get("transition_rows_read")}
            quantities["singlet_transitions"] = brief
        if root is not None:
            answerable["selected_root"] = bool(checks["singlet_transitions_complete"] and root <= len(rows))
            if answerable["selected_root"]:
                brief["selected_root"] = rows[root - 1]
                brief["oscillator_strength_unit"] = "dimensionless"
            else:
                missing.append(f"Root {root} was not verified in a complete electric-dipole singlet table.")
            answerable["requested_quantity"] = answerable["selected_root"]

    diagnostics = {k: source[k]["text"] for k in ("scf_failure", "scf_error", "error_termination", "opt_failure",
                                                  "response_failure", "response_spin_mismatch")
                   if k in source}
    if diagnostics:
        answerable["failure_diagnosis"] = checks["single_job_scope"]
        locations.update(diagnostics)
        locations.add("scf_maxiter")
    observed = {k: conditions.get(k) for k in ("charge", "multiplicity", "atom_count", "solvent")}
    observed.update({k: conditions[k] for k in ("tda", "roots", "scf_maxiter") if k in conditions})
    summary = {
        "output": str(output), "requested_task": task, "observed_task": result["observed_task"],
        "inspection_completed": True, "process_exit_code": result["process_exit_code"],
        "normal_termination": result["normal_termination"], "orca_version": result["orca_version"],
        "conditions": {"input_keywords": conditions["keywords"] or None, "observed": observed},
        "submitted_conditions": result.get("submitted_conditions"),
        "checks": {k: checks[k] for k in relevant_checks}, "answerable": answerable, "quantities": quantities,
        "evidence": {k: {"line": v["line"]} for k, v in source.items() if k in locations},
        "missing": missing,
    }
    if diagnostics:
        summary["diagnostics"] = diagnostics
    if "constraints" in source and task in ("opt", "freq", "optfreq"):
        summary["constraint_note"] = "Optimization constraints are recorded. A free local minimum is unverified."
    if "launch_error" in result:
        summary["launch_error"] = result["launch_error"]
    if "isotope_mass_evidence" in result:
        summary["checks"]["isotope_masses_verified"] = masses_verified
        summary["isotope_mass_evidence"] = result["isotope_mass_evidence"]
    return summary
