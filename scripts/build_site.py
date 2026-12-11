"""Build a clean, aggregate-only static showcase; no dataset or model artifacts."""
import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

from diabetes_lab.evaluation import evaluate

ROOT = Path(__file__).resolve().parents[1]
COPY = {
    "site/index.html": "index.html",
    "site/style.css": "style.css",
    "site/app.js": "app.js",
    "site/robots.txt": "robots.txt",
    "site/sitemap.xml": "sitemap.xml",
    "assets/branding/logo.svg": "assets/logo.svg",
}
ALLOWLIST = frozenset(COPY.values()) | {"metrics.json", "build-info.json"}
TOP_KEYS = {"scope", "seed", "samples", "features", "train", "test", "folds",
            "train_counts", "test_counts", "missing_counts", "selected_by_training_cv",
            "models", "versions"}
MODEL_KEYS = {"id", "name", "cv_f1", "accuracy", "balanced_accuracy",
              "precision", "recall", "f1", "roc_auc", "confusion"}
FEATURE_NAMES = {"signal_a", "signal_b", "signal_c", "noise_a", "noise_b", "noise_c"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_aggregate(data):
    require(set(data) == TOP_KEYS and data["scope"] == "synthetic-education-only", "unexpected aggregate keys")
    require((data["samples"], data["features"], data["train"], data["test"], data["folds"], data["seed"])
            == (600, 6, 480, 120, 5, 31415), "unexpected experiment metadata")
    for key, total in (("train_counts", 480), ("test_counts", 120)):
        counts = data[key]
        require(len(counts) == 2 and all(type(x) is int and x > 0 for x in counts)
                and sum(counts) == total, "invalid class counts")
    require(set(data["missing_counts"]) == FEATURE_NAMES and
            all(type(x) is int and 0 <= x <= 480 for x in data["missing_counts"].values()), "invalid missingness")
    require(set(data["versions"]) == {"numpy", "scikit_learn"} and
            all(isinstance(v, str) and re.fullmatch(r"[0-9][0-9A-Za-z.+-]{0,39}", v)
                for v in data["versions"].values()), "invalid versions")
    names = {"baseline": "Majority baseline", "logistic": "Logistic regression",
             "knn": "K-nearest neighbors", "svm": "Support vector machine"}
    require([m["id"] for m in data["models"]] == list(names), "unexpected model list")
    for model in data["models"]:
        require(set(model) == MODEL_KEYS and model["name"] == names[model["id"]], "unexpected model fields")
        require(all(type(model[k]) in (int, float) and 0 <= model[k] <= 1
                    for k in MODEL_KEYS - {"id", "name", "confusion"}), "invalid metric")
        cm = model["confusion"]
        require(len(cm) == 2 and all(len(row) == 2 and all(type(x) is int and x >= 0 for x in row)
                                    for row in cm), "invalid matrix")
        require([sum(row) for row in cm] == data["test_counts"], "invalid matrix totals")
    require(data["selected_by_training_cv"] == max(data["models"], key=lambda m: m["cv_f1"])["id"]
            or data["selected_by_training_cv"] in [m["id"] for m in data["models"]
                if m["cv_f1"] == max(v["cv_f1"] for v in data["models"])], "invalid selection")


def build(output):
    output = Path(output)
    require(not output.exists(), "output directory must not exist")
    output.mkdir(parents=True)
    for source, destination in COPY.items():
        original = ROOT / source
        require(original.is_file() and not original.is_symlink() and original.resolve().is_relative_to(ROOT),
                "invalid source path")
        target = output / destination
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(original, target)
    # Retain the license notice in the static copy without widening its allowlist.
    notice = (ROOT / "LICENSE").read_text(encoding="utf-8")
    require(notice.startswith("MIT License\n") and "--" not in notice, "invalid HTML license notice")
    index = output / "index.html"
    html = index.read_text(encoding="utf-8")
    index.write_text(html.replace("</head>", "<!--\n" + notice + "-->\n</head>", 1), encoding="utf-8")
    require(notice in index.read_text(encoding="utf-8"), "license notice missing")
    metrics = evaluate()
    verify_aggregate(metrics)
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    require(re.fullmatch(r"[a-f0-9]{40}", sha), "invalid git SHA")
    (output / "build-info.json").write_text(json.dumps({"scope": "synthetic-education-only", "commit": sha}) + "\n")
    require({p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()} == ALLOWLIST,
            "unexpected output file")
    print("PASS aggregate-only Pages allowlist: " + ", ".join(sorted(ALLOWLIST)))
    print("SYNTHETIC_METRICS " + json.dumps(metrics, separators=(",", ":"), allow_nan=False))
    return sha


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
