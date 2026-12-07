# scripts

- run_baseline.py: the Section 5 baseline under a uniform prior on 1..300 (about 10 s).
- run_extension.py: the sealed extension, 9 priors by 2 fits by 125 values of n. Checks the seal and refuses to overwrite an output directory.
- run_extension_amend1.py: AMENDMENT-1 wrapper; imports the sealed runner unchanged and creates the output directory before the first progress line. Writes results/extension-amend-1/.
