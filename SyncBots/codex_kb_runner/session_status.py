"""Persist bounded validation status for recovery after interrupted model streams."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import time


class SessionStatus:
    def __init__(self, path: str):
        self.path = Path(path) if path else None
        self.active: dict[str, dict] = {}
        self.completed: list[dict] = []

    def observe(self, event: dict, kind: str, exempt: bool, budget: dict) -> None:
        if self.path is None:
            return
        item = event.get("item") or {}
        item_id = str(item.get("id", ""))
        if item.get("type") != "command_execution" or not item_id:
            return
        if event.get("type") == "item.started" and kind and not exempt:
            self.active[item_id] = {
                "item_id": item_id, "kind": kind, "started_at": time.time(),
                "command_sha256": hashlib.sha256(str(item.get("command", "")).encode()).hexdigest(),
            }
        elif event.get("type") == "item.completed" and item_id in self.active:
            self.completed.append({
                **self.active.pop(item_id), "exit_code": item.get("exit_code"),
                "finished_at": time.time(),
            })
            self.completed = self.completed[-12:]
        else:
            return
        value = {
            "updated_at": time.time(), "budget": dict(budget),
            "active": list(self.active.values()), "completed": self.completed,
            "instruction": "An active item may lack a completion event after disconnect. Check the original session/process before restarting; this state does not grant budget exemptions.",
        }
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.path.with_suffix(".tmp")
        temporary.write_text(json.dumps(value), encoding="utf-8")
        os.replace(temporary, self.path)
