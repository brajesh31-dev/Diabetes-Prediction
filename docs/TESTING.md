# Testing and setup

Use Python 3.11 or 3.12 in a fresh virtual environment. From the repository root:

```sh
python -m venv .venv
# Activate the environment using your shell's activation command.
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s tests -v
python -m diabetes_lab.evaluation
python -m scripts.check_repository
python -m scripts.build_site _site
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open http://localhost:8000/. The builder requires a fresh output directory. The console prints aggregate evaluation only. It does not read external datasets or save estimators.

For the browser tests, install Playwright using the same range as CI and its Chromium test browser, then run:

```sh
python -m pip install 'playwright>=1.50,<2'
python -m playwright install chromium
python -m scripts.check_site
```

The tests build and serve an isolated artifact at /Diabetes-Prediction/ on loopback. They check exact SHA, aggregate counts and confusion matrices, keyboard navigation, focus visibility, selected states, mobile touch emulation, reduced motion, no form or health input, no device access, no external page requests and no horizontal page overflow. They do not establish screen-reader behavior, WCAG conformance, physical mobile device compatibility or other browser engines.

The unit suite verifies seed determinism, invalid inputs, split disjointness and stratification, training-only fitting, test-time transform stability, aggregate matrix arithmetic, schema rejection of record-level data and model weights. Review exact-SHA CI evidence before publication. No original CSV/notebook is required or permitted in CI.
