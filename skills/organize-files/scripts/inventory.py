"""Read-only inventory of a stable local directory. Emit JSON Lines."""
import argparse
import hashlib
import json
import os
import stat
from collections import Counter
from contextlib import contextmanager
from fnmatch import fnmatchcase
from pathlib import Path

PACKAGES = {".app", ".photoslibrary", ".bundle", ".pages", ".numbers", ".key", ".xcodeproj"}


@contextmanager
def directory(parent, parts):
    """Pin each directory while opening its child without following links."""
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open(".", flags, dir_fd=parent)
    try:
        for part in parts:
            child = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


def identity(info):
    return dict(device=info.st_dev, inode=info.st_ino, bytes=info.st_size,
                mtime_ns=info.st_mtime_ns, ctime_ns=info.st_ctime_ns)


def scan(folder, prefix, args):
    for name in sorted(os.listdir(folder)):
        path = prefix / name
        row = {"path": str(path)}
        try:
            info = os.stat(name, dir_fd=folder, follow_symlinks=False)
            if name.startswith(".") or stat.S_ISLNK(info.st_mode):
                row["skipped"] = "Dot-prefixed entry or symbolic link"
            elif stat.S_ISDIR(info.st_mode):
                if args.recursive and path.suffix.lower() not in PACKAGES:
                    with directory(folder, [name]) as child:
                        try:
                            os.stat(".git", dir_fd=child, follow_symlinks=False)
                        except FileNotFoundError:
                            yield from scan(child, path, args)
                            continue
                row["skipped"] = "Directory or package"
            elif not stat.S_ISREG(info.st_mode):
                row["skipped"] = "Special file"
            elif args.include and not any(fnmatchcase(name, pattern) for pattern in args.include):
                row["skipped"] = "Outside selection"
            else:
                row.update(identity(info))
        except OSError as error:
            row["error"] = str(error)
        yield row


def hash_file(root, row):
    path = Path(row["path"])
    expected = {key: value for key, value in row.items() if key != "path"}
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with directory(root, path.parent.parts) as parent:
        fd = os.open(path.name, flags, dir_fd=parent)
        with os.fdopen(fd, "rb") as stream:
            if identity(os.fstat(fd)) != expected:
                raise OSError("File changed before hashing")
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
            if identity(os.fstat(fd)) != expected:
                raise OSError("File changed while hashing")
    with directory(root, path.parent.parts) as parent:
        if identity(os.stat(path.name, dir_fd=parent, follow_symlinks=False)) != expected:
            raise OSError("Path changed while hashing")
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--recursive", action="store_true")
    parser.add_argument("--include", action="append", help="Case-sensitive filename glob, repeatable")
    parser.add_argument("--metadata-only", action="store_true")
    args = parser.parse_args()
    if not hasattr(os, "O_NOFOLLOW") or os.open not in os.supports_dir_fd or os.listdir not in os.supports_fd:
        parser.error("Use a scoped listing on systems without no-follow directory handles")
    try:
        with directory(None, args.source.parts) as root:
            rows = scan(root, Path(), args)
            if not args.metadata_only:
                rows = list(rows)
                counts = Counter(row["bytes"] for row in rows if "bytes" in row)
            for row in rows:
                if not args.metadata_only and "bytes" in row and counts[row["bytes"]] > 1:
                    try:
                        row["sha256"] = hash_file(root, row)
                    except OSError as error:
                        row["error"] = str(error)
                print(json.dumps(row))
    except OSError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
