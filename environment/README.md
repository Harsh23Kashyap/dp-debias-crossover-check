# Environment

Needs uv (0.11 or later) and network access for the first install only.

```
cd environment
uv sync            # creates .venv from uv.lock: numpy 2.3.4, scipy 1.16.3, mpmath 1.3.0, pytest 8.4.2
.venv/bin/python -m pytest -q ../tests
.venv/bin/python ../scripts/run_baseline.py results/baseline-fresh   # path is relative to the package root
```

The extension (scripts/run_extension.py) refuses to start unless results/freeze.json matches the sealed files, and refuses to write into an existing output directory.
