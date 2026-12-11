# Installation

The lab runs locally with Python 3.11 or 3.12. It requires no dataset download, database, API key, account, model checkpoint or health record.

## Prerequisites

Install Python and Git. Confirm `python --version` reports a supported interpreter; on Windows use `py -3.12` if necessary. Run commands from the repository root, not from inside the package.

```sh
git clone https://github.com/brajesh31-dev/Diabetes-Prediction.git
cd Diabetes-Prediction
python -m venv .venv
```

Activation commands:

| Shell | Command |
|---|---|
| Bash/zsh | `source .venv/bin/activate` |
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |

If PowerShell policy prevents activation, invoke the environment's Python executable directly; do not weaken machine-wide policy.

```sh
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s tests -v
```

Dependencies resolve within bounded ranges, not an immutable lockfile. Python 3.11 may resolve older compatible NumPy and scikit-learn versions than 3.12. See the [verified checkpoint](VERIFICATION.md) for historical versions. Use a fresh environment and record `python -m pip freeze` when comparing experiments; do not commit that environment or any fitted estimators.

## Optional browser tools

```sh
python -m pip install 'playwright>=1.50,<2'
python -m playwright install chromium
python -m scripts.check_site
```

Installing packages and Chromium requires network access. The lab itself generates data locally and the staged showcase uses local assets only. Linux runners may require Playwright's documented browser system dependencies. The website can be browsed without Python once its static artifact has been built.

Continue with [usage](USAGE.md), [tests](TESTING.md) or [troubleshooting](TROUBLESHOOTING.md).
