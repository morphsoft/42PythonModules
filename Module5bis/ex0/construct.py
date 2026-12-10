"""The Sealed Laboratory: tell whether Python runs inside a venv."""

import os
import site
import sys


def in_virtual_env() -> bool:
    """A venv changes sys.prefix, while sys.base_prefix stays global."""
    return sys.prefix != sys.base_prefix


def site_packages(prefix: str) -> str:
    """Return the folder where pip installs reagents for this prefix."""
    for path in site.getsitepackages([prefix]):
        if path.endswith("site-packages"):
            return path
    return os.path.join(prefix, "site-packages")


def report_open() -> None:
    """Explain that nothing is isolated and how to seal the room."""
    print("LABORATORY STATUS: You are working in the open")
    print()
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print()
    print("Global reagent installation path:")
    print(site_packages(sys.base_prefix))
    print()
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate # On Windows")
    print()
    print("Then run this program again.")


def report_sealed() -> None:
    """Describe the virtual environment that is running this program."""
    env_path = sys.prefix
    print("LABORATORY STATUS: The laboratory is sealed")
    print()
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(env_path)}")
    print(f"Environment Path: {env_path}")
    print()
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print()
    print("Reagent installation path:")
    print(site_packages(env_path))
    print()
    print("Global reagent path, left outside the seal:")
    print(site_packages(sys.base_prefix))


def main() -> None:
    """Pick the report that matches the running interpreter."""
    if in_virtual_env():
        report_sealed()
    else:
        report_open()


if __name__ == "__main__":
    main()
