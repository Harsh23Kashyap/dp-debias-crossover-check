"""AMENDMENT-1 runner: the sealed scripts/run_extension.py, unchanged, with its output directory created before the first progress line.

The sealed runner appended progress.jsonl before any file in its output directory existed, so the first run stopped after one cell.
This wrapper imports the sealed module, makes append_progress create the parent directory, and writes to a new directory.
Seal check, cohort, fits, numerics and the refuse-to-overwrite rule all come from the sealed module.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_extension as sealed

_append = sealed.integrity.append_progress


def append_progress(path, record):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    _append(path, record)


sealed.integrity.append_progress = append_progress

if __name__ == "__main__":
    sealed.main("results/extension-amend-1")
