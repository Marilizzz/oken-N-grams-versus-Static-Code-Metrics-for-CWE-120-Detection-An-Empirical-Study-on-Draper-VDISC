"""
Runs everything on your own computer (no Colab):  python run_all.py
Folder layout (everything in the same folder):
    run_all.py, build_dataset.py, experiments_cwe120.py, make_tables.py
    files (2).zip (or the 11 VDISC_train_parte*.csv), VDISC_validate.csv, VDISC_test.csv
If the run is interrupted, run it again: it resumes from the saved features/checkpoints (cache_* folder).
Output: overleaf_results.zip (upload its contents to Overleaf)
"""
import os, sys, subprocess, glob, zipfile

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
os.environ.setdefault("DATA_DIR", ".")
os.environ.setdefault("CSV_PATH", "vdisc_clean.csv")
os.environ.setdefault("FIT_SAMPLE", "100000")

def run(script):
    print(f"\n=== {script} ===", flush=True)
    r = subprocess.run([sys.executable, "-u", script])
    if r.returncode != 0:
        sys.exit(f"{script} stopped (exit code {r.returncode}). Run `python run_all.py` again to resume.")

if not os.path.exists(os.environ["CSV_PATH"]):
    run("build_dataset.py")
else:
    print("Using existing", os.environ["CSV_PATH"])
run("experiments_cwe120.py")
run("make_tables.py")

files = glob.glob("table_*.tex") + ["results_text.tex", "results/pr_curves.png"]
with zipfile.ZipFile("overleaf_results.zip", "w") as z:
    for f in files:
        z.write(f, os.path.basename(f))
print("\nDONE. Upload the files inside overleaf_results.zip to Overleaf:", [os.path.basename(f) for f in files])
