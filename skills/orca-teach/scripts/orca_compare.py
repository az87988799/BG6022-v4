"""Check the two fixed-geometry SP results against their own inputs and compare their energies."""

from collections import Counter
from decimal import Decimal, localcontext
from pathlib import Path

KJ_MOL_PER_EH = Decimal("2625.49964")


def _same_geometry(atoms, geometry):
    evaluated = geometry.get("atoms", [])
    if geometry.get("unit") != "angstrom" or len(evaluated) != len(atoms):
        return False
    # ORCA prints each Cartesian component to six decimal places in angstroms.
    for atom, (symbol, x, y, z) in zip(atoms, evaluated):
        if atom.symbol != symbol or max(abs(atom.x - x), abs(atom.y - y), abs(atom.z - z)) > 0.000000500001:
            return False
    return True


def checked_member(source, atoms, keywords, result, *, input_lines=()):
    directory = Path(result["job_directory"])
    actual = result["conditions"]
    submitted = result["submitted_conditions"]
    geometry = result["quantities"].get("evaluated_geometry", {})
    checks = {
        "task_verified": result["checks"]["task_verified"],
        "scf_converged": result["checks"]["scf_converged"],
        "normal_termination": result["normal_termination"],
        "geometry_matches_source": _same_geometry(atoms, geometry),
        "charge_matches": actual.get("charge") == submitted["charge"],
        "multiplicity_matches": actual.get("multiplicity") == submitted["multiplicity"],
        "keywords_match": Counter(word.casefold() for word in actual["keywords"]) ==
                          Counter(word.casefold() for word in keywords),
        "gas_phase_matches": not actual.get("solvent") and not any(
            line.strip().lower().startswith(("%cpcm", "%cosmo", "%solv"))
            for line in actual["input_echo_lines"]),
    }
    verified = result["process_exit_code"] == 0 and all(checks.values())
    evidence = result["evidence"]
    used = ("keywords", "charge", "multiplicity", "evaluated_geometry", "scf_convergence", "electronic_energy",
            "normal_termination", "scf_failure", "scf_error", "error_termination", "solvent")
    locations = {key: {"line": evidence[key]["line"]} for key in used if key in evidence}
    for key in ("scf_convergence", "normal_termination", "scf_failure", "scf_error", "error_termination"):
        if key in evidence:
            locations[key]["text"] = evidence[key]["text"]
    if verified:
        locations["electronic_energy"]["text"] = evidence["electronic_energy"]["text"]
    member = {
        "source": str(source), "input": str(directory / "job.inp"), "output": str(directory / "job.out"),
        "result": str(directory / "result.json"), "source_copy": str(directory / "input.xyz"),
        "orca_version": result["orca_version"],
        "input_evidence": [{"line": i, "text": line} for i, line in enumerate(input_lines, 1)
                           if line.startswith(("!", "%", "* xyz "))],
        "process_exit_code": result["process_exit_code"], "status": "verified" if verified else "failed",
        "checks": checks, "evidence": locations,
        "energy": result["quantities"]["electronic_energy"] if verified else None,
    }
    if not verified:
        member["missing"] = list(result["missing"]) + [key for key, passed in checks.items() if not passed]
        member["observed"] = {key: actual.get(key) for key in ("charge", "multiplicity", "keywords", "solvent")}
        member["diagnostics"] = {key: evidence[key]["text"] for key in ("scf_failure", "scf_error", "error_termination")
                                 if key in evidence}
        if "launch_error" in result:
            member["diagnostics"]["launch_error"] = result["launch_error"]
    return member


def format_comparison(report):
    difference = report["difference"]
    if difference is None:
        lines = [f"{report['direction']} unavailable"]
    else:
        delta, molar = (Decimal(difference[key]) for key in ("Eh", "kJ/mol"))
        lines = [f"{report['direction']} = {delta:+} Eh = {molar:+} kJ/mol"]
    c = report["conditions"]
    lines.append(f"Fixed-geometry SP, {c['medium']}, {c['method']} {c.get('basis', '')}".rstrip() +
                 f", charge {c['charge']}, multiplicity {c['multiplicity']}, {c['cores']} core(s), "
                 f"MaxCore {c['maxcore_mb_per_process']} MB/process. XYZ in angstroms, electronic energies in Eh.")
    for label, member in report["members"].items():
        lines.append(f"{label} {member['status']} | XYZ {member['source']}")
        if "input" in member:
            settings = " | ".join(f"L{row['line']} {row['text']}" for row in member["input_evidence"])
            lines.append(f"  Input {member['input']} | {settings}")
            code = member["process_exit_code"]
            lines.append(f"  Output {member['output']} | ORCA {member['orca_version'] or 'unknown'}, "
                         f"exit {code if code is not None else 'unknown'}")
            keys = ("scf_convergence", "electronic_energy", "normal_termination", "scf_failure",
                    "scf_error", "error_termination")
            quoted = set()
            for key in keys:
                row = member["evidence"].get(key, {})
                if "text" in row and row["line"] not in quoted:
                    lines.append(f"    L{row['line']} {row['text']}")
                    quoted.add(row["line"])
            if member["status"] == "verified":
                geom = member["evidence"]["evaluated_geometry"]["line"]
                lines.append(f"  Evaluated geometry at L{geom}, charge, multiplicity and model match the input.")
            lines.append(f"  Result {member['result']}")
        if member.get("missing"):
            lines.append("  Missing: " + " | ".join(member["missing"]))
        for key, text in member.get("diagnostics", {}).items():
            if key not in member.get("evidence", {}):
                lines.append(f"  {key}: {text}")
    lines.append(f"Comparison {report['comparison_file']}")
    return "\n".join(lines)


def energy_difference(members):
    if any(member["status"] != "verified" for member in members.values()):
        return None
    a, b = (Decimal(members[key]["energy"]["value"]) for key in ("A", "B"))
    # Include all printed digits when subtracting, including different exponents,
    # then retain the precision of the Hartree-to-molar conversion.
    exponent = min(a.as_tuple().exponent, b.as_tuple().exponent)
    with localcontext() as ctx:
        ctx.prec = max(28, max(a.adjusted(), b.adjusted()) - exponent + len(KJ_MOL_PER_EH.as_tuple().digits) + 3)
        difference = b - a
        return {"Eh": str(difference), "kJ/mol": str(difference * KJ_MOL_PER_EH)}
