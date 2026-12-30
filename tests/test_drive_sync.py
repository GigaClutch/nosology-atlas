"""Offline unit tests for the Google Drive workbench sync bridge (`backend/drive_sync.py`)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest

from backend.config import settings
from backend.drive_sync import (
    FOLDER_MIME,
    GDOC_MIME,
    GDriveCLI,
    pull_outputs_from_drive,
    push_workbench_to_drive,
)


class FakeDriveClient:
    """In-memory Drive mock implementing `DriveBackend` for deterministic offline testing."""

    def __init__(self) -> None:
        self._seq = 0
        self.nodes: dict[str, dict[str, Any]] = {}
        self.contents: dict[str, bytes] = {}
        self.upload_calls: list[tuple[str, str]] = []
        self.update_calls: list[str] = []

    def _next_id(self, prefix: str = "id") -> str:
        self._seq += 1
        return f"{prefix}_{self._seq}"

    def search_folder(self, name: str, parent_id: str | None = None) -> dict[str, Any] | None:
        for n in self.nodes.values():
            if n["mimeType"] != FOLDER_MIME or n.get("trashed"):
                continue
            if n["name"] == name and (parent_id is None or n.get("parent_id") == parent_id):
                return dict(n)
        return None

    def list_children(self, folder_id: str) -> list[dict[str, Any]]:
        return [
            dict(n)
            for n in self.nodes.values()
            if n.get("parent_id") == folder_id and not n.get("trashed")
        ]

    def mkdir(self, name: str, parent_id: str | None = None) -> dict[str, Any]:
        fid = self._next_id("dir")
        node = {
            "id": fid,
            "name": name,
            "mimeType": FOLDER_MIME,
            "parent_id": parent_id,
            "trashed": False,
        }
        self.nodes[fid] = node
        return dict(node)

    def upload(self, local_path: Path, parent_id: str, mime_type: str | None = None) -> dict[str, Any]:
        raw = local_path.read_bytes()
        fid = self._next_id("file")
        node = {
            "id": fid,
            "name": local_path.name,
            "mimeType": mime_type or "text/plain",
            "parent_id": parent_id,
            "md5Checksum": hashlib.md5(raw).hexdigest(),
            "modifiedTime": f"2026-12-30T10:00:{self._seq:02d}Z",
            "size": str(len(raw)),
            "trashed": False,
        }
        self.nodes[fid] = node
        self.contents[fid] = raw
        self.upload_calls.append((parent_id, local_path.name))
        return dict(node)

    def update(self, file_id: str, local_path: Path, mime_type: str | None = None) -> dict[str, Any]:
        raw = local_path.read_bytes()
        self.contents[file_id] = raw
        self.nodes[file_id]["md5Checksum"] = hashlib.md5(raw).hexdigest()
        self.nodes[file_id]["modifiedTime"] = f"2026-12-30T11:00:{len(self.update_calls):02d}Z"
        self.nodes[file_id]["size"] = str(len(raw))
        self.update_calls.append(file_id)
        return dict(self.nodes[file_id])

    def download(self, file_id: str, out_path: Path) -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(self.contents[file_id])

    def export(self, file_id: str, out_path: Path, fmt: str = "txt") -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(self.contents[file_id])

    def put_remote_file(self, name: str, parent_id: str, content: str, *, mime_type: str = "application/json") -> str:
        fid = self._next_id("rem")
        raw = content.encode("utf-8")
        self.nodes[fid] = {
            "id": fid,
            "name": name,
            "mimeType": mime_type,
            "parent_id": parent_id,
            "md5Checksum": hashlib.md5(raw).hexdigest(),
            "modifiedTime": f"2026-12-30T12:00:{self._seq:02d}Z",
            "size": str(len(raw)),
            "trashed": False,
        }
        self.contents[fid] = raw
        return fid


def test_gdrive_cli_parses_mutate_stdout_ids() -> None:
    assert GDriveCLI._parse_mutate_id("Created folder: prompts (ID: 1Std1EJBr-dGHmp43qfsq9N1MaQ_UC0C0)")["id"] == "1Std1EJBr-dGHmp43qfsq9N1MaQ_UC0C0"
    assert GDriveCLI._parse_mutate_id("Uploaded: README.md (ID: 1D7U_FYelW3MNqvkDLBVaTALEGLKmWBEk)")["id"] == "1D7U_FYelW3MNqvkDLBVaTALEGLKmWBEk"
    assert GDriveCLI._parse_mutate_id("Updated: QUEUE.json (ID: abc_123-XYZ)")["id"] == "abc_123-XYZ"


def test_drive_sync_incremental_push_and_resilient_pull(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "cache_dir", tmp_path / "cache")
    wb = tmp_path / "workbench"
    for sub in ("prompts", "packets/cond_a", "packets/cond_b", "packets/cond_c", "outputs", "logs"):
        (wb / sub).mkdir(parents=True, exist_ok=True)

    (wb / "README.md").write_text("# Workbench\n", encoding="utf-8")
    (wb / "CLAUDE_INSTRUCTIONS.md").write_text("# Claude\n", encoding="utf-8")
    (wb / "GEMINI_INSTRUCTIONS.md").write_text("# Gemini\n", encoding="utf-8")
    (wb / "QUEUE.md").write_text("# Queue\n", encoding="utf-8")
    (wb / "QUEUE.json").write_text(
        json.dumps(
            {
                "items": [
                    {"slug": "cond_a", "stage": "scout", "assigned_to": "claude"},
                    {"slug": "cond_b", "stage": "scout", "assigned_to": "gemini"},
                    {"slug": "cond_c", "stage": "scout", "assigned_to": "claude"},
                ]
            }
        ),
        encoding="utf-8",
    )
    (wb / "prompts" / "00_research_scout.md").write_text("# Scout Prompt\n", encoding="utf-8")
    (wb / "logs" / "claude_log.md").write_text("# Claude Log\n", encoding="utf-8")
    (wb / "logs" / "gemini_log.md").write_text("# Gemini Log\n", encoding="utf-8")
    for s in ("cond_a", "cond_b", "cond_c"):
        (wb / "packets" / s / "00_scout_packet.md").write_text(f"# Packet {s}\n", encoding="utf-8")

    fake = FakeDriveClient()

    # 1. Push with scouts_per_agent=1 -> mirrors cond_a (claude #1) and cond_b (gemini #1), defers cond_c
    r1 = push_workbench_to_drive(workbench_dir=wb, client=fake, scouts_per_agent=1, max_workers=1)
    assert not r1["errors"]
    assert r1["uploaded"] == 10  # 5 root + 1 prompt + 2 logs + 2 packets
    assert r1["updated"] == 0
    packets_fid = fake.search_folder("packets", parent_id=r1["root_folder_id"])["id"]
    mirrored_packet_dirs = {c["name"] for c in fake.list_children(packets_fid)}
    assert mirrored_packet_dirs == {"cond_a", "cond_b"}

    # 2. Re-push with zero changes -> 0 uploads, 0 updates (100% incremental skip!)
    r2 = push_workbench_to_drive(workbench_dir=wb, client=fake, scouts_per_agent=1, max_workers=1)
    assert r2["uploaded"] == 0
    assert r2["updated"] == 0
    assert r2["skipped"] == 10

    # 3. Modify QUEUE.md locally -> updates in-place (preserves Drive file ID), never overwrites Drive logs
    (wb / "QUEUE.md").write_text("# Queue v2\n", encoding="utf-8")
    logs_fid = fake.search_folder("logs", parent_id=r1["root_folder_id"])["id"]
    claude_log_node = next(c for c in fake.list_children(logs_fid) if c["name"] == "claude_log.md")
    fake.contents[claude_log_node["id"]] = b"# Claude Log\n| 2026-12-30 | cond_a | scout | ok |\n"
    fake.nodes[claude_log_node["id"]]["modifiedTime"] = "2026-12-30T15:00:00Z"

    r3 = push_workbench_to_drive(workbench_dir=wb, client=fake, scouts_per_agent=1, max_workers=1)
    assert r3["updated"] == 1
    assert r3["uploaded"] == 0
    # Agent's remote log entry must still be intact on Drive!
    assert b"cond_a" in fake.contents[claude_log_node["id"]]

    # 4. Simulate 3 different agent output drop styles on Drive:
    #    (a) nested `outputs/cond_a/00_scout.json`
    #    (b) native Google Doc `outputs/cond_b/00_scout` (exported as txt -> saved as 00_scout.json!)
    #    (c) flat drop `outputs/cond_c.00_scout.json` -> normalized into `outputs/cond_c/00_scout.json`!
    outputs_fid = fake.search_folder("outputs", parent_id=r1["root_folder_id"])["id"]
    cond_a_out = fake.mkdir("cond_a", parent_id=outputs_fid)["id"]
    cond_b_out = fake.mkdir("cond_b", parent_id=outputs_fid)["id"]
    fake.put_remote_file("00_scout.json", cond_a_out, '[{"title": "Paper A"}]')
    fake.put_remote_file("00_scout", cond_b_out, '[{"title": "Paper B"}]', mime_type=GDOC_MIME)
    fake.put_remote_file("cond_c.00_scout.json", outputs_fid, '[{"title": "Paper C"}]')

    p1 = pull_outputs_from_drive(workbench_dir=wb, client=fake)
    assert not p1["errors"]
    assert set(p1["pulled_outputs"]) == {
        "outputs/cond_a/00_scout.json",
        "outputs/cond_b/00_scout.json",
        "outputs/cond_c/00_scout.json",
    }
    assert "logs/claude_log.md" in p1["pulled_logs"]
    assert (wb / "outputs" / "cond_a" / "00_scout.json").read_text(encoding="utf-8") == '[{"title": "Paper A"}]'
    assert (wb / "outputs" / "cond_b" / "00_scout.json").read_text(encoding="utf-8") == '[{"title": "Paper B"}]'
    assert (wb / "outputs" / "cond_c" / "00_scout.json").read_text(encoding="utf-8") == '[{"title": "Paper C"}]'
    assert "cond_a" in (wb / "logs" / "claude_log.md").read_text(encoding="utf-8")

    # 5. Second pull with unchanged remote files skips everything cleanly
    p2 = pull_outputs_from_drive(workbench_dir=wb, client=fake)
    assert p2["pulled_outputs"] == []
    assert p2["pulled_logs"] == []
    assert p2["skipped_unchanged"] >= 4
