#!/usr/bin/env python3
"""Read-only discovery of changed local review notes; never claims they were read."""
import argparse
import hashlib
import json
from pathlib import Path
import sys


def scan(root, baseline):
    root = Path(root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Source directory does not exist: {root}")
    old = baseline.get("files", {})
    excluded = set(baseline.get("exclude_filenames", ["evaluation-method-frozen.md"]))
    current = {}
    for path in sorted(root.rglob("*.md")):
        if path.name in excluded:
            continue
        relative = str(path.relative_to(root))
        current[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    records = []
    for relative in sorted(set(current) | set(old)):
        before, after = old.get(relative), current.get(relative)
        status = "missing" if after is None else "new" if before is None else "unchanged" if before == after else "changed"
        records.append({"path": relative, "status": status, "sha256": after})
    return {"root": str(root), "read_only": True, "content_read_claim": False,
            "counts": {key: sum(row["status"] == key for row in records) for key in ["new", "changed", "missing", "unchanged"]},
            "files": records}


def main():
    default = Path(__file__).resolve().parents[1] / "references" / "source-index.json"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, default=default)
    parser.add_argument("--root", type=Path)
    args = parser.parse_args()
    try:
        baseline = json.loads(args.baseline.read_text())
        if not isinstance(baseline, dict) or not isinstance(baseline.get("files", {}), dict):
            raise ValueError("Baseline must contain a files mapping")
        root = args.root or baseline.get("root")
        if not root:
            raise ValueError("Provide --root or a baseline root")
        result = scan(root, baseline)
    except (OSError, ValueError, TypeError) as error:
        print(json.dumps({"error": str(error), "read_only": True}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
