"""Record the Python version and the version of every package the project's scripts load.

Reads every .py file in scripts/ and finds each module it imports (with Python's own parser, not by text search).
Modules that come with Python itself, and the project's own modules, need no install and are listed separately.
Every other module is matched to the installed package that provides it, and its installed version is recorded.

Writes:
- requirements.txt: one "package==version" line per package, the form pip reads to reinstall the same versions
- documentation/software_versions.txt: a plain-text copy with the Python version, the operating system, each
  package with the scripts that load it, and how to restore them

Stops with an error if a module the scripts load is not installed, so the record cannot silently leave one out.
Changes no data.

Run from the project folder:  python3 scripts/record_versions.py
"""
import ast
import importlib.metadata as md
import platform
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def imported_modules():
    """Top-level module name -> sorted list of scripts that import it."""
    found = {}
    for p in sorted(SCRIPTS.glob("*.py")):
        for node in ast.walk(ast.parse(p.read_text())):
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                names = [node.module]
            else:
                continue
            for n in names:
                found.setdefault(n.split(".")[0], set()).add(p.name)
    return {k: sorted(v) for k, v in found.items()}


def main():
    mods = imported_modules()
    own = {p.stem for p in SCRIPTS.glob("*.py")}
    stdlib = {m for m in mods if m in sys.stdlib_module_names}
    third = sorted(set(mods) - stdlib - own)
    providers = md.packages_distributions()

    packages, missing = {}, []
    for m in third:
        dists = providers.get(m)
        if not dists:
            missing.append(m)
            continue
        name = dists[0]
        packages.setdefault(name, {"version": md.version(name), "modules": set(), "scripts": set()})
        packages[name]["modules"].add(m)
        packages[name]["scripts"].update(mods[m])
    if missing:
        sys.exit(f"Not installed, so not recorded: {', '.join(missing)}")

    py = platform.python_version()
    req = [f"# Python {py}. Packages the project's scripts load, at the versions used; written by "
           f"scripts/record_versions.py on {date.today()}.",
           f"# Restore with: python3 -m pip install -r requirements.txt"]
    req += [f"{n}=={v['version']}" for n, v in sorted(packages.items(), key=lambda kv: kv[0].lower())]
    (ROOT / "requirements.txt").write_text("\n".join(req) + "\n")

    lines = [
        "Software versions used in this project",
        f"Recorded {date.today()} by scripts/record_versions.py from the scripts in scripts/.",
        "",
        f"Python: {py} ({platform.python_implementation()})",
        f"Operating system: {platform.system()} {platform.release()} ({platform.machine()})",
        "",
        "Packages the scripts load (install these; versions as used):",
    ]
    for n, v in sorted(packages.items(), key=lambda kv: kv[0].lower()):
        lines.append(f"  {n}=={v['version']}")
        lines.append(f"      imported as: {', '.join(sorted(v['modules']))}; loaded by: {', '.join(sorted(v['scripts']))}")
    lines += [
        "",
        f"Part of Python itself, no install needed: {', '.join(sorted(stdlib))}",
        f"The project's own modules, in scripts/: {', '.join(sorted(set(mods) & own))}",
        "",
        "How to restore them:",
        f"Install Python {py} from python.org, then in the project folder run \"python3 -m pip install -r",
        "requirements.txt\", which installs exactly the package versions listed above. To keep them apart from other",
        "Python work on the same computer, first make and activate a fresh environment with \"python3 -m venv .venv\".",
        "",
        "requirements.txt in the project folder holds the same package lines in the form pip reads.",
    ]
    (ROOT / "documentation" / "software_versions.txt").write_text("\n".join(lines) + "\n")

    print("\n".join(lines))
    print(f"\nModules the scripts load that are missing from the record: {', '.join(missing) or 'none'}")
    print("Wrote requirements.txt and documentation/software_versions.txt")


if __name__ == "__main__":
    main()
