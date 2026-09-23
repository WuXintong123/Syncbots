#!/usr/bin/env python3
"""Transparent command shim used to record complete build invocations.

The shim writes one small metadata event and then ``exec``s the real tool.
Build/test stdout, stderr, signals, and exit status are left untouched.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shlex
import sys
import time
import uuid


def _canonical(command: str) -> tuple[str, ...]:
    text = str(command or "").strip()
    try:
        return tuple(shlex.split(text))
    except ValueError:
        return tuple(text.split())


def main() -> int:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--real", required=True)
    parser.add_argument("--events", required=True)
    parser.add_argument("--commands", required=True)
    parser.add_argument("--name", required=True)
    args, rest = parser.parse_known_args()

    if rest and rest[0] == "--":
        rest = rest[1:]
    actual_tokens = (args.name, *rest)
    try:
        configured = json.loads(args.commands)
    except json.JSONDecodeError:
        configured = []
    matched = any(actual_tokens == _canonical(str(command)) for command in configured)
    if matched:
        event = {
            "event": "validation_started",
            "kind": "build",
            "item_id": os.environ.get("CODEX_COMMAND_ITEM_ID", ""),
            "invocation_id": uuid.uuid4().hex,
            "command": " ".join(shlex.quote(x) for x in actual_tokens),
            "command_hash": hashlib.sha256(
                "\0".join(actual_tokens).encode()
            ).hexdigest()[:16],
            "timestamp": time.time(),
        }
        try:
            os.makedirs(os.path.dirname(args.events), exist_ok=True)
            with open(args.events, "a", encoding="utf-8") as output:
                output.write(json.dumps(event, ensure_ascii=False) + "\n")
                output.flush()
        except OSError:
            pass

    os.execv(args.real, [args.real, *rest])
    return 127


if __name__ == "__main__":
    raise SystemExit(main())
