"""Stocking the reagents: check the external libraries of the lab."""

import importlib
import os
import sys

REAGENTS = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
}


def check_reagent(name: str, purpose: str) -> bool:
    """Import one reagent and print its version, or say it is missing."""
    try:
        module = importlib.import_module(name)
    except ImportError:
        print(f"[MISSING] {name} - {purpose} unavailable")
        return False
    version = getattr(module, "__version__", "unknown version")
    print(f"[OK] {name} ({version}) - {purpose} ready")
    return True


def explain_managers() -> None:
    """Show how pip and Poetry handle the same declared reagents."""
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved")
    print("  versions in poetry.lock so every install is identical.")


def explain_install(missing: list[str]) -> None:
    """Print the install commands for pip and for Poetry."""
    folder = os.path.dirname(os.path.abspath(__file__))
    try:
        folder = os.path.relpath(folder)
    except ValueError:
        pass
    requirements = os.path.join(folder, "requirements.txt")
    where = "" if folder == "." else f" (inside {folder})"
    print(f"Missing reagents: {', '.join(missing)}")
    print("Install them with pip:")
    print(f"  pip install -r {requirements}")
    print(f"Or with Poetry{where}:")
    print("  poetry install")
    print("  poetry run python loading.py")


def main() -> int:
    """Check every reagent, compare the managers, report what is missing."""
    print("REAGENT STATUS: Loading reagents...")
    print("Checking dependencies:")
    missing: list[str] = []
    for name, purpose in REAGENTS.items():
        if not check_reagent(name, purpose):
            missing.append(name)
    print()
    explain_managers()
    print()
    if len(missing) > 0:
        explain_install(missing)
        return 1
    print("All reagents present and accounted for.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
