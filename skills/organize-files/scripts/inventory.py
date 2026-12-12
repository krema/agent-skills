"""Read-only inventory. Emit one JSON record per entry."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("--recursive", action="store_true")
args = parser.parse_args()
root = args.source
if root.is_symlink() or not root.is_dir():
    parser.error("Expected a directory that is not a symlink")
records = []
packages = {".app", ".photoslibrary", ".bundle", ".pages", ".numbers", ".key", ".xcodeproj"}


def scan(folder):
    try:
        entries = sorted(folder.iterdir())
    except OSError as error:
        records.append({"path": str(folder), "error": str(error)})
        return
    for path in entries:
        row = {"path": str(path.relative_to(root))}
        try:
            if path.is_symlink() or path.name.startswith("."):
                row["skipped"] = "Hidden entry or symbolic link"
            elif path.is_dir():
                if args.recursive and path.suffix.lower() not in packages and not (path / ".git").exists():
                    scan(path)
                    continue
                row["skipped"] = "Directory or package"
            elif path.is_file():
                info = path.stat()
                row.update(bytes=info.st_size, mtime_ns=info.st_mtime_ns)
            else:
                row["skipped"] = "Special file"
        except OSError as error:
            row["error"] = str(error)
        records.append(row)


scan(root)
counts = Counter(row.get("bytes") for row in records)
for row in records:
    if "bytes" in row and counts[row["bytes"]] > 1:
        path = root / row["path"]
        try:
            digest = hashlib.sha256()
            if path.is_symlink():
                raise OSError("Entry became a symbolic link")
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            info = path.stat()
            if (info.st_size, info.st_mtime_ns) != (row["bytes"], row["mtime_ns"]):
                raise OSError("File changed during verification")
            row["sha256"] = digest.hexdigest()
        except OSError as error:
            row["error"] = str(error)
    print(json.dumps(row, ensure_ascii=False))
