#!/usr/bin/env python3
"""Local cache for the career base stored in Google Drive.

The Drive connector is only reachable by the agent, so this script never talks to
the network: it keeps the cached copies and a manifest of the Drive ids and
modification times the agent reports.

    cache.py root [FOLDER_ID]              read or set the base root folder
    cache.py folder PATH [FOLDER_ID]       read or set a subfolder id
    cache.py check PATH ID MODIFIED ...    "fresh" or "stale" for each triple
    cache.py put PATH ID MODIFIED SOURCE   store a downloaded file
    cache.py commit PATH ID MODIFIED       record the upload of the cached file
    cache.py ref PATH                      upload reference and size of a cached file
    cache.py path PATH                     absolute path of the cached copy
    cache.py list                          dump the manifest
"""
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path


def home():
    return Path(os.environ.get("CAREER_CACHE", "~/.cache/career-consultant")).expanduser().resolve()


def load():
    try:
        return json.loads((home() / "manifest.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"root": None, "folders": {}, "files": {}}


def save(manifest):
    home().mkdir(parents=True, exist_ok=True, mode=0o700)
    temporary = home() / "manifest.json.tmp"
    temporary.write_text(json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    temporary.chmod(0o600)
    temporary.replace(home() / "manifest.json")


def local(relative):
    base = home() / "files"
    target = (base / relative).resolve()
    if base not in target.parents:
        raise SystemExit(f"path escapes the cache: {relative}")
    return target


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry(identifier, modified, path):
    return {"id": identifier, "modifiedTime": modified, "sha256": digest(path)}


def state(manifest, relative, identifier, modified):
    known = manifest["files"].get(relative)
    path = local(relative)
    fresh = (
        known is not None
        and path.is_file()
        and known["id"] == identifier
        and known["modifiedTime"] == modified
        and known["sha256"] == digest(path)
    )
    return "fresh" if fresh else "stale"


def pending_edit(manifest, relative):
    known = manifest["files"].get(relative)
    path = local(relative)
    return known is not None and path.is_file() and known["sha256"] != digest(path)


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    command, args = argv[0], argv[1:]
    manifest = load()

    if command == "root" and len(args) <= 1:
        if args:
            manifest["root"] = args[0]
            save(manifest)
        print(manifest["root"] or "")
    elif command == "folder" and len(args) in (1, 2):
        if len(args) == 2:
            manifest["folders"][args[0]] = args[1]
            save(manifest)
        print(manifest["folders"].get(args[0], ""))
    elif command == "check" and args and len(args) % 3 == 0:
        for relative, identifier, modified in zip(args[::3], args[1::3], args[2::3]):
            note = " (local edit not uploaded)" if pending_edit(manifest, relative) else ""
            print(f"{state(manifest, relative, identifier, modified)}{note}\t{relative}")
    elif command == "put" and len(args) == 4:
        relative, identifier, modified, source = args
        if pending_edit(manifest, relative):
            raise SystemExit(f"{relative} has a local edit not uploaded; merge it before overwriting")
        target = local(relative)
        target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        shutil.copyfile(source, target)
        target.chmod(0o600)
        manifest["files"][relative] = entry(identifier, modified, target)
        save(manifest)
        print(target)
    elif command == "commit" and len(args) == 3:
        relative, identifier, modified = args
        target = local(relative)
        if not target.is_file():
            raise SystemExit(f"not cached: {relative}")
        manifest["files"][relative] = entry(identifier, modified, target)
        save(manifest)
        print("ok")
    elif command == "ref" and len(args) == 1:
        target = local(args[0])
        if not target.is_file():
            raise SystemExit(f"not cached: {args[0]}")
        print(f"sha256:{digest(target)}:{target}")
        print(f"size:{target.stat().st_size}")
    elif command == "path" and len(args) == 1:
        print(local(args[0]))
    elif command == "list" and not args:
        print(json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
