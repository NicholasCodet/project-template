#!/usr/bin/env python3
"""Verify reviewed external skill files against the local registry."""

import hashlib
import json
import os
import re
from pathlib import Path


def verify():
    root = Path('.agents/skills').resolve()
    registry = json.loads(Path('.agents/skills.json').read_text(encoding='utf-8'))
    for skill in registry['skills']:
        path = Path(skill['path'])
        if path.is_absolute() or '..' in path.parts or not path.resolve().is_relative_to(root):
            raise ValueError(f"Unsafe skill path: {path}")
        if path.is_symlink() or not path.is_dir():
            raise ValueError(f"Invalid skill directory: {path}")
        expected = skill.get('integrity')
        if not isinstance(expected, dict) or not expected:
            raise ValueError(f"Missing integrity records: {path}")
        actual = {}
        def fail_on_walk_error(error):
            raise error

        for directory, dirs, files in os.walk(path, followlinks=False, onerror=fail_on_walk_error):
            for name in sorted(dirs + files):
                entry = Path(directory) / name
                if entry.is_symlink():
                    raise ValueError(f"Symlink in skill bundle: {entry}")
                if entry.is_dir():
                    continue
                if not entry.is_file():
                    raise ValueError(f"Unsupported file in skill bundle: {entry}")
                actual[entry.relative_to(path).as_posix()] = hashlib.sha256(entry.read_bytes()).hexdigest()
        for name, digest in expected.items():
            if not isinstance(name, str) or not isinstance(digest, str) or not re.fullmatch(r'[0-9a-f]{64}', digest):
                raise ValueError(f"Invalid integrity record in {path}")
        for name in sorted(actual.keys() | expected.keys()):
            if name not in actual:
                raise ValueError(f"Missing file: {path / name}")
            if name not in expected:
                raise ValueError(f"Unexpected file: {path / name}")
            if actual[name] != expected[name]:
                raise ValueError(f"Modified file: {path / name}")
        print(f"Verified integrity: {skill['name']}")


if __name__ == '__main__':
    try:
        verify()
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SystemExit(str(error))
