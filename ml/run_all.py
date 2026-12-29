"""Reproduce everything: download, prepare, train, evaluate and export.

Steps whose output already exists are skipped, so an interrupted run can simply
be started again. Takes a few hours on a 6-core CPU without a GPU.

Usage: python ml/run_all.py
"""

import subprocess
import sys
import time
from pathlib import Path

from config import ARTIFACTS, CACHE, DATA

HERE = Path(__file__).resolve().parent
MODELS = ["cnn", "baseline", "debiased", "field"]  # "field" starts from "debiased"


def run(*command):
    started = time.time()
    print(f"\n=== {' '.join(command)}  [{time.strftime('%H:%M:%S')}]", flush=True)
    subprocess.run([sys.executable, "-u", str(HERE / command[0]), *command[1:]], check=True)
    print(f"=== finished in {(time.time() - started) / 60:.1f} min", flush=True)


def main():
    cached = (CACHE / "pdoc_split.npy").exists()  # written last by prepare_data.py
    if not cached:
        if not (DATA / "pv").exists():
            run("download_data.py")
        run("prepare_data.py")
    for name in MODELS:
        if not (ARTIFACTS / f"{name}.history.json").exists():
            run("train.py", name)
    run("evaluate.py")
    run("export_onnx.py")


if __name__ == "__main__":
    main()
