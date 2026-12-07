# Data and licenses

- Data: none downloaded. Every number comes from synthetic computation in src/debias.py at the paper's Section 5 setting (eps1 = eps2 = 0.5, m = 0.5, L = 1, k = 10).
- Paper: arXiv 2502.13314v4, CC BY-SA 4.0. We quote only its reported values (crossover n = 13, peak near 15, ratio about 1.9, SD(M_U) about 29 at n = 0 read from Figure 1). No text or figure is copied. The PDF and source bundle stay out of the public release.
- Our code and site: MIT (LICENSE).
- Python dependencies (environment/uv.lock): numpy 2.3.4 (BSD 3-Clause), scipy 1.16.3 (BSD 3-Clause), mpmath 1.3.0 (BSD 3-Clause), pytest 8.4.2 (MIT, tests only).
- Site build tools (dev dependencies, not shipped in website/dist/): Vite (MIT), TypeScript (Apache 2.0).
- No third-party code is copied into this package.
