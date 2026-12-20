"""Master script: runs every step of the project in order, each in its own fresh Python process.

Run from the project folder:  python3 scripts/run_all.py

Order: the numbered scripts 01 to 18, with scripts/figure_style.py (colors for the HTML report, palette check and
style sample) run just before the first script that draws figures (09). Each step is reported as it finishes, with
its time. If a step fails, the run stops there and says which step and why; later steps are not run.

Step 01 needs an internet connection: it checks the files in data/raw against Kaggle and downloads any that are
missing (about 1.1 GB; no account or key needed). Files already present and matching Kaggle are not downloaded again.

At the end it lists every file the run wrote or changed and saves the report to output/run_all_log.txt.
"""
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
WATCH = ["data/processed", "output", "documentation", "docs", "presentation"]  # folders the steps write to (data/raw is checked too)


def steps():
    numbered = sorted(p for p in SCRIPTS.glob("[0-9][0-9]_*.py"))
    order = []
    for p in numbered:
        if p.name.startswith("09_"):
            order.append(SCRIPTS / "figure_style.py")
        order.append(p)
    return order


def snapshot():
    files = {}
    for folder in WATCH + ["data/raw"]:
        for p in (ROOT / folder).rglob("*"):
            if p.is_file() and p.name != "run_all_log.txt":
                st = p.stat()
                files[p.relative_to(ROOT).as_posix()] = (st.st_mtime_ns, st.st_size)
    return files


def main():
    if sys.version_info < (3, 11):
        sys.exit(f"This project needs Python 3.11 or newer; this is Python {sys.version.split()[0]}. "
                 "See 'How to run everything' in README.md.")
    missing = [m for m in ("pandas", "numpy", "pyarrow", "matplotlib", "scipy")
               if subprocess.run([sys.executable, "-I", "-c", f"import {m}"], capture_output=True).returncode]
    if missing:
        sys.exit(f"Missing Python packages: {', '.join(missing)}. Install them with: "
                 f"{Path(sys.executable).name} -m pip install -r requirements.txt")
    lines = []

    def say(text=""):
        print(text, flush=True)
        lines.append(text)

    order = steps()
    before = snapshot()
    start = time.time()
    say(f"Run started {datetime.now():%Y-%m-%d %H:%M:%S} with Python {sys.version.split()[0]}; {len(order)} steps.")
    for i, script in enumerate(order, 1):
        t0 = time.time()
        say(f"[{i:2d}/{len(order)}] {script.name} ...")
        result = subprocess.run([sys.executable, "-I", str(script)], cwd=ROOT, capture_output=True, text=True)
        secs = time.time() - t0
        if result.returncode != 0:
            say(f"        FAILED after {secs:.1f} s (exit code {result.returncode}). Last lines of its output:")
            for ln in (result.stdout + result.stderr).strip().splitlines()[-15:]:
                say(f"        | {ln}")
            say("Run stopped; later steps were not run.")
            (ROOT / "output" / "run_all_log.txt").write_text("\n".join(lines) + "\n")
            sys.exit(1)
        say(f"        done in {secs:.1f} s")
    total = time.time() - start

    after = snapshot()
    written = sorted(f for f, sig in after.items() if before.get(f) != sig)
    say(f"\nAll {len(order)} steps finished in {total / 60:.1f} minutes ({total:.0f} s).")
    say(f"Files written or changed by this run ({len(written)}):")
    for f in written:
        say(f"  {f}")
    (ROOT / "output" / "run_all_log.txt").write_text("\n".join(lines) + "\n")
    print("Saved this report to output/run_all_log.txt")


if __name__ == "__main__":
    main()
