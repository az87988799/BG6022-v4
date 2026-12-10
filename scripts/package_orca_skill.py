"""Build a standalone orca-teach or orca-fast skill directory from the checkout."""

import argparse
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

REPO = Path(__file__).resolve().parents[1]
SHARED = REPO / "skills" / "orca-teach"
COMMON_FILES = (
    "scripts/orca_job.py",
    "scripts/orca_compare.py",
    "scripts/orca_evidence.py",
    "scripts/orca_summary.py",
    "scripts/bond_modes.py",
    "scripts/conformer_populations.py",
    "references/chemistry.md",
)


def package_skill(name: str, destination: Path) -> Path:
    destination = destination.resolve()
    target = destination / name
    if target.exists():
        raise FileExistsError(f"{target} already exists; choose a fresh destination")
    resources = COMMON_FILES
    if name == "orca-teach":
        resources += ("scripts/prepare_structure.py", "references/teaching.md")
    destination.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination) as temporary:
        staged = Path(temporary) / name
        staged.mkdir()
        shutil.copyfile(REPO / "skills" / name / "SKILL.md", staged / "SKILL.md")
        for relative in resources:
            output = staged / relative
            output.parent.mkdir(exist_ok=True)
            shutil.copyfile(SHARED / relative, output)
        staged.rename(target)
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", choices=("orca-teach", "orca-fast"))
    parser.add_argument("--dest", type=Path, default=REPO / "dist" / "skills",
                        help="parent of the new skill directory (default: dist/skills)")
    args = parser.parse_args()
    try:
        target = package_skill(args.skill, args.dest)
    except OSError as error:
        parser.exit(1, f"{error}\n")
    print(target)


if __name__ == "__main__":
    main()
