"""Fail-closed verifier for the public AEGIS release payload."""
import argparse
import hashlib
import re
from pathlib import Path

def verify(root, manifest):
    root = Path(root).resolve()
    expected = {}
    for line in Path(manifest).read_text(encoding="utf-8").splitlines():
        digest, sep, name = line.partition("  ")
        if not sep or not re.fullmatch(r"[0-9a-f]{64}", digest) or name in expected:
            raise ValueError("Invalid or duplicate manifest entry")
        rel = Path(name)
        if rel.is_absolute() or ".." in rel.parts or not name.startswith("plugins/aegis-audit/"):
            raise ValueError("Invalid payload path")
        expected[name] = digest
    if not expected:
        raise ValueError("Empty manifest")
    payload = root / "plugins/aegis-audit"
    actual = set()
    for p in payload.rglob("*"):
        if p.is_symlink():
            raise ValueError("Symlink forbidden: " + str(p))
        if p.is_file():
            actual.add(p.relative_to(root).as_posix())
    if actual != set(expected):
        raise ValueError(f"Missing: {set(expected)-actual}; extra: {actual-set(expected)}")
    for name, digest in expected.items():
        p = root / name
        if not p.resolve().is_relative_to(root) or hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            raise ValueError("Hash mismatch: " + name)
    return len(expected)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--manifest", default="releases/v0.6.0/SHA256SUMS")
    args = parser.parse_args()
    print(f"Verified {verify(args.root, args.manifest)} public payload files")
