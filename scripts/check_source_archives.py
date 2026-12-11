"""Verify GitHub-generated source archives without extracting them.

Run from a checked-out commit with the two archives downloaded for that SHA.
Every archived file must match the exact tracked Git blob, and every tracked
file must be present. This complements, not replaces, provenance review.
"""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import stat
import subprocess
import tarfile
import zipfile

from scripts.check_repository import ROOT_FILES, ROOT_DIRS, ALLOWED_SUFFIXES

ROOT = Path(__file__).resolve().parents[1]
MAX_FILE = 2_000_000
MAX_TOTAL = 20_000_000


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def expected_tree():
    entries = {}
    for entry in git("ls-tree", "-r", "-z", "HEAD").split(b"\0"):
        if not entry:
            continue
        meta, raw_name = entry.split(b"\t", 1)
        mode, kind, blob = meta.decode("ascii").split()
        name = raw_name.decode("utf-8")
        path = PurePosixPath(name)
        require(kind == "blob" and mode in ("100644", "100755"), "nonregular Git entry")
        require(name in ROOT_FILES or
                (path.parts[0] in ROOT_DIRS and path.suffix.lower() in ALLOWED_SUFFIXES),
                f"out-of-scope source: {name}")
        content = git("cat-file", "blob", blob)
        require(len(content) <= MAX_FILE, f"oversized source: {name}")
        require(b"\0" not in content, f"binary source: {name}")
        content.decode("utf-8")
        entries[name] = (len(content), hashlib.sha256(content).digest())
        if name == "LICENSE":
            require(b"Copyright (c) 2026 Brajesh Kumar" in content, "MIT notice missing")
    require({"LICENSE", "THIRD_PARTY_NOTICES.md", "docs/PROVENANCE.md"} <= entries.keys(),
            "required notices missing")
    require(sum(size for size, _ in entries.values()) <= MAX_TOTAL, "source tree too large")
    return entries


def check_members(members, expected):
    seen, roots = set(), set()
    total = 0
    for name, kind, size, read in members:
        parts = name.rstrip("/").split("/")
        require(all(p and p not in (".", "..") for p in parts) and "\\" not in name,
                f"unsafe archive path: {name}")
        roots.add(parts[0])
        require(len(roots) == 1, "multiple archive roots")
        require(kind in ("file", "dir"), f"nonregular archive entry: {name}")
        if kind == "dir":
            continue
        relative = "/".join(parts[1:])
        require(relative in expected and relative not in seen, f"unexpected/duplicate: {relative}")
        expected_size, expected_hash = expected[relative]
        require(size == expected_size and size <= MAX_FILE, f"size mismatch: {relative}")
        total += size
        require(total <= MAX_TOTAL, "archive size limit")
        payload = read()
        require(len(payload) == size and hashlib.sha256(payload).digest() == expected_hash,
                f"content mismatch: {relative}")
        seen.add(relative)
    require(seen == expected.keys(), "source archive missing tracked files")
    return len(seen)


def inspect_zip(path, expected):
    with zipfile.ZipFile(path) as archive:
        def members():
            for info in archive.infolist():
                mode = stat.S_IFMT(info.external_attr >> 16)
                kind = ("dir" if info.is_dir() and mode in (0, stat.S_IFDIR)
                        else "file" if not info.is_dir() and mode in (0, stat.S_IFREG)
                        else "other")
                yield info.filename, kind, info.file_size, lambda: archive.read(info)
        return check_members(members(), expected)


def inspect_tar(path, expected):
    with tarfile.open(path, "r:gz") as archive:
        def members():
            for info in archive:
                kind = "dir" if info.isdir() else "file" if info.isfile() else "other"
                yield info.name, kind, info.size, lambda: archive.extractfile(info).read()
        return check_members(members(), expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip_path", type=Path)
    parser.add_argument("tar_path", type=Path)
    args = parser.parse_args()
    expected = expected_tree()
    sha = git("rev-parse", "HEAD").decode().strip()
    for label, path, inspect in (("ZIP", args.zip_path, inspect_zip),
                                 ("tar.gz", args.tar_path, inspect_tar)):
        count = inspect(path, expected)
        print(f"PASS GitHub source {label}: {sha}, {count} files match exact Git blobs; MIT and provenance present")


if __name__ == "__main__":
    main()
