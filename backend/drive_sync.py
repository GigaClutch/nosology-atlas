"""Google Drive Sync Bridge for the Scheduled Dual-Agent Workbench.

Mirrors `handoff/workbench/` to a private Google Drive folder (`Nosology_Atlas_Workbench`)
so external scheduled Claude and Gemini agents can read `QUEUE.json` + `packets/` and write
JSON outputs to `outputs/` with zero local terminal commands:

- Privacy-safe: stores Drive folder/file ID state ONLY in gitignored
  `data/cache/drive_workbench_state.json` and NEVER shares the Drive folder publicly.
- Idempotent & incremental: tracks SHA-256 hashes (push) and `modifiedTime`/`md5Checksum`
  (pull), updating existing Drive files in-place (`mutate update`) so file IDs never churn.
- Resilient output intake: downloads `.json` and `.json.txt` files, exports native Google
  Docs (`application/vnd.google-apps.document`) via `--format txt`, and normalizes flat
  `<slug>.<stage>.json` drops inside `outputs/` into `outputs/<slug>/<stage>.json`.

Usage:
    python -m backend.drive_sync bootstrap
    python -m backend.drive_sync pull
    python -m backend.drive_sync push
    python -m backend.drive_sync sync [--auto-publish]
    python -m backend.drive_sync status
"""

from __future__ import annotations

import argparse
import asyncio
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import re
import subprocess
import threading
from typing import Any, Protocol

from backend.agents.nosology import seed_atlas_if_empty
from backend.config import settings
from backend.db import AtlasDB
from backend.models import utc_now_iso
from backend.storage.dossier_store import DossierStore, atomic_write_json
from backend.workbench import STAGE_SPECS, WORKBENCH_DIR, advance_workbench

DEFAULT_DRIVE_FOLDER_NAME = "Nosology_Atlas_Workbench"
FOLDER_MIME = "application/vnd.google-apps.folder"
GDOC_MIME = "application/vnd.google-apps.document"

ROOT_SYNC_FILES: tuple[str, ...] = (
    "README.md",
    "CLAUDE_INSTRUCTIONS.md",
    "GEMINI_INSTRUCTIONS.md",
    "QUEUE.json",
    "QUEUE.md",
)

KNOWN_STAGE_OUTPUTS: set[str] = {spec[1] for spec in STAGE_SPECS.values()}
KNOWN_STAGE_STEMS: set[str] = {name[:-5] for name in KNOWN_STAGE_OUTPUTS}


class DriveBackend(Protocol):
    """Minimal Drive client interface (implemented by `GDriveCLI` and fakes in tests)."""

    def search_folder(self, name: str, parent_id: str | None = None) -> dict[str, Any] | None: ...
    def list_children(self, folder_id: str) -> list[dict[str, Any]]: ...
    def mkdir(self, name: str, parent_id: str | None = None) -> dict[str, Any]: ...
    def upload(self, local_path: Path, parent_id: str, mime_type: str | None = None) -> dict[str, Any]: ...
    def update(self, file_id: str, local_path: Path, mime_type: str | None = None) -> dict[str, Any]: ...
    def download(self, file_id: str, out_path: Path) -> None: ...
    def export(self, file_id: str, out_path: Path, fmt: str = "txt") -> None: ...


class GDriveCLI:
    """Thin subprocess wrapper around the preinstalled official `gdrive` CLI."""

    _ID_RE = re.compile(r"\(ID:\s*([A-Za-z0-9_-]+)\)")

    def __init__(self, binary: str = "gdrive", timeout_sec: float = 90.0, max_retries: int = 7) -> None:
        self.binary = binary
        self.timeout_sec = timeout_sec
        self.max_retries = max_retries

    def _run(self, args: list[str], *, expect_json: bool = True) -> Any:
        import time

        cmd = [self.binary, *args]
        if expect_json and "--json" not in cmd:
            cmd.append("--json")

        last_err = ""
        for attempt in range(self.max_retries):
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=self.timeout_sec,
                check=False,
            )
            if proc.returncode == 0:
                if not expect_json:
                    return proc.stdout.strip()
                raw = proc.stdout.strip()
                if not raw:
                    return None
                return json.loads(raw)

            last_err = (proc.stderr or proc.stdout or "").strip()
            transient = any(
                tok in last_err
                for tok in ("RATE_LIMIT_EXCEEDED", "rateLimitExceeded", "429", "503", "backendError")
            )
            if transient and attempt + 1 < self.max_retries:
                time.sleep(min(45.0, 4.0 * (2**attempt)))
                continue
            raise RuntimeError(f"gdrive command failed ({' '.join(args[:3])}): {last_err}")
        raise RuntimeError(f"gdrive command exhausted retries ({' '.join(args[:3])}): {last_err}")

    @staticmethod
    def _extract_list(payload: Any) -> list[dict[str, Any]]:
        if isinstance(payload, list):
            return [x for x in payload if isinstance(x, dict)]
        if isinstance(payload, dict):
            for key in ("files", "items", "results"):
                val = payload.get(key)
                if isinstance(val, list):
                    return [x for x in val if isinstance(x, dict)]
        return []

    @classmethod
    def _parse_mutate_id(cls, output: str, fallback_name: str = "") -> dict[str, Any]:
        text = (output or "").strip()
        if text.startswith("{"):
            parsed = json.loads(text)
            if isinstance(parsed, dict) and parsed.get("id"):
                return parsed
        m = cls._ID_RE.search(text)
        if m:
            return {"id": m.group(1), "name": fallback_name}
        raise RuntimeError(f"Could not parse Drive ID from gdrive output: {text!r}")

    def search_folder(self, name: str, parent_id: str | None = None) -> dict[str, Any] | None:
        args = ["readonly", "search", "--name-exact", name, "--type", "folder"]
        if parent_id:
            args.extend(["--parent-id", parent_id])
        rows = self._extract_list(self._run(args, expect_json=True))
        for r in rows:
            if r.get("name") == name and r.get("mimeType") == FOLDER_MIME and not r.get("trashed"):
                return r
        return rows[0] if rows else None

    def list_children(self, folder_id: str) -> list[dict[str, Any]]:
        rows = self._extract_list(self._run(["readonly", "ls", folder_id, "--max", "0"], expect_json=True))
        return [r for r in rows if not r.get("trashed")]

    def mkdir(self, name: str, parent_id: str | None = None) -> dict[str, Any]:
        args = ["mutate", "mkdir", name]
        if parent_id:
            args.extend(["--parent", parent_id])
        return self._parse_mutate_id(self._run(args, expect_json=False), fallback_name=name)

    def upload(self, local_path: Path, parent_id: str, mime_type: str | None = None) -> dict[str, Any]:
        args = ["mutate", "upload", str(local_path), "--parent", parent_id]
        if mime_type:
            args.extend(["--mime-type", mime_type])
        return self._parse_mutate_id(self._run(args, expect_json=False), fallback_name=local_path.name)

    def update(self, file_id: str, local_path: Path, mime_type: str | None = None) -> dict[str, Any]:
        args = ["mutate", "update", file_id, str(local_path)]
        if mime_type:
            args.extend(["--mime-type", mime_type])
        return self._parse_mutate_id(self._run(args, expect_json=False), fallback_name=local_path.name)

    def download(self, file_id: str, out_path: Path) -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        self._run(["readonly", "download", file_id, "--out", str(out_path)], expect_json=False)

    def export(self, file_id: str, out_path: Path, fmt: str = "txt") -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        self._run(["readonly", "export", file_id, str(out_path), "--format", fmt], expect_json=False)


def _state_path() -> Path:
    settings.cache_dir.mkdir(parents=True, exist_ok=True)
    return settings.cache_dir / "drive_workbench_state.json"


def _load_state() -> dict[str, Any]:
    sp = _state_path()
    if not sp.exists():
        return {
            "folder_name": DEFAULT_DRIVE_FOLDER_NAME,
            "root_folder_id": None,
            "folders": {},
            "files": {},
            "pulled": {},
            "updated_at": None,
        }
    return json.loads(sp.read_text(encoding="utf-8"))


def _save_state(state: dict[str, Any]) -> None:
    state["updated_at"] = utc_now_iso()
    atomic_write_json(_state_path(), state)


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _mime_for_file(path: Path) -> str:
    suf = path.suffix.lower()
    if suf == ".json":
        return "application/json"
    if suf == ".md":
        return "text/markdown"
    return "text/plain"


def _ensure_root_and_top_folders(
    client: DriveBackend,
    state: dict[str, Any],
    folder_name: str = DEFAULT_DRIVE_FOLDER_NAME,
) -> tuple[str, dict[str, str]]:
    """Ensure the root Drive folder and top-level subfolders exist and cache their IDs."""
    root_id = state.get("root_folder_id")
    if not root_id:
        found = client.search_folder(folder_name)
        if found:
            root_id = found["id"]
        else:
            created = client.mkdir(folder_name)
            root_id = created["id"]
        state["root_folder_id"] = root_id
        state["folder_name"] = folder_name

    folders: dict[str, str] = state.setdefault("folders", {})
    top_names = ("prompts", "packets", "outputs", "logs")
    if all(sub in folders for sub in top_names):
        return root_id, folders

    existing_children = {
        c["name"]: c["id"]
        for c in client.list_children(root_id)
        if c.get("mimeType") == FOLDER_MIME
    }
    for sub in top_names:
        if sub in existing_children:
            folders[sub] = existing_children[sub]
        elif sub not in folders:
            created = client.mkdir(sub, parent_id=root_id)
            folders[sub] = created["id"]

    return root_id, folders


def _select_active_packet_slugs(
    workbench_dir: Path,
    *,
    scouts_per_agent: int | None = 12,
) -> set[str] | None:
    """Return slugs whose packets should be mirrored on Drive (all active stages + rolling scout buffer per agent).

    Returns `None` when `scouts_per_agent` is None or `QUEUE.json` is absent (sync all packet folders).
    """
    qpath = workbench_dir / "QUEUE.json"
    if scouts_per_agent is None or not qpath.exists():
        return None
    data = json.loads(qpath.read_text(encoding="utf-8"))
    selected: set[str] = set()
    scout_counts = {"claude": 0, "gemini": 0}
    for it in data.get("items") or []:
        slug = it.get("slug")
        stage = it.get("stage")
        if not slug:
            continue
        if stage in ("extract", "synthesize", "audit", "repair", "re_audit"):
            selected.add(slug)
        elif stage == "scout":
            agent = it.get("assigned_to")
            if agent in scout_counts and scout_counts[agent] < scouts_per_agent:
                selected.add(slug)
                scout_counts[agent] += 1
    return selected


def push_workbench_to_drive(
    *,
    workbench_dir: Path = WORKBENCH_DIR,
    client: DriveBackend | None = None,
    folder_name: str = DEFAULT_DRIVE_FOLDER_NAME,
    max_workers: int = 2,
    force: bool = False,
    scouts_per_agent: int | None = 12,
) -> dict[str, Any]:
    """Incrementally push coordinator files, prompts, and active packets to Google Drive.

    Never overwrites existing `logs/*.md` or `outputs/*` files on Drive (those belong to agents).
    """
    cli = client or GDriveCLI()
    state = _load_state()
    root_id, folders = _ensure_root_and_top_folders(cli, state, folder_name=folder_name)
    file_map: dict[str, dict[str, Any]] = state.setdefault("files", {})
    lock = threading.Lock()

    # Pre-index existing Drive children in root, prompts/, packets/, logs/ to avoid duplicate uploads
    parent_children_cache: dict[str, dict[str, dict[str, Any]]] = {}

    def _children_by_name(parent_id: str) -> dict[str, dict[str, Any]]:
        with lock:
            if parent_id in parent_children_cache:
                return parent_children_cache[parent_id]
        rows = cli.list_children(parent_id)
        by_name = {r["name"]: r for r in rows if r.get("name")}
        with lock:
            parent_children_cache[parent_id] = by_name
        return by_name

    # Collect (rel_path, local_path, parent_id, only_if_missing_on_drive)
    tasks: list[tuple[str, Path, str, bool]] = []

    for fname in ROOT_SYNC_FILES:
        lp = workbench_dir / fname
        if lp.exists():
            tasks.append((fname, lp, root_id, False))

    prompts_dir = workbench_dir / "prompts"
    if prompts_dir.exists():
        for lp in sorted(prompts_dir.glob("*.md")):
            tasks.append((f"prompts/{lp.name}", lp, folders["prompts"], False))

    logs_dir = workbench_dir / "logs"
    if logs_dir.exists():
        for lp in sorted(logs_dir.glob("*.md")):
            # Seed logs on Drive only if absent; agents append to them on Drive!
            tasks.append((f"logs/{lp.name}", lp, folders["logs"], True))

    # Ensure active packet slug folders exist on Drive (rolling window keeps Drive fast & uncluttered)
    packets_dir = workbench_dir / "packets"
    active_slugs = _select_active_packet_slugs(workbench_dir, scouts_per_agent=scouts_per_agent)
    packet_slug_dirs: list[Path] = (
        sorted(
            d
            for d in packets_dir.iterdir()
            if d.is_dir() and (active_slugs is None or d.name in active_slugs)
        )
        if packets_dir.exists()
        else []
    )
    packets_parent_id = folders["packets"]
    uncached_slug_dirs = [d for d in packet_slug_dirs if f"packets/{d.name}" not in folders]
    missing_slugs: list[str] = []
    if uncached_slug_dirs:
        existing_packet_folders = {
            name: row["id"]
            for name, row in _children_by_name(packets_parent_id).items()
            if row.get("mimeType") == FOLDER_MIME
        }
        for d in uncached_slug_dirs:
            key = f"packets/{d.name}"
            if d.name in existing_packet_folders:
                folders[key] = existing_packet_folders[d.name]
            else:
                missing_slugs.append(d.name)

    def _create_slug_folder(slug: str) -> tuple[str, str]:
        created = cli.mkdir(slug, parent_id=packets_parent_id)
        return slug, created["id"]

    if missing_slugs:
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            for fut in as_completed([pool.submit(_create_slug_folder, s) for s in missing_slugs]):
                slug, fid = fut.result()
                folders[f"packets/{slug}"] = fid
                parent_children_cache[fid] = {}
        _save_state(state)

    for d in packet_slug_dirs:
        fid = folders[f"packets/{d.name}"]
        for lp in sorted(d.glob("*.md")):
            tasks.append((f"packets/{d.name}/{lp.name}", lp, fid, False))

    uploaded = 0
    updated = 0
    skipped = 0
    errors: list[dict[str, str]] = []

    def _sync_one(rel_path: str, lp: Path, parent_id: str, only_if_missing: bool) -> str:
        sha = _sha256_file(lp)
        with lock:
            prev = file_map.get(rel_path)

        if only_if_missing:
            if prev and prev.get("id"):
                return "skipped"
            siblings = _children_by_name(parent_id)
            if lp.name in siblings:
                with lock:
                    file_map[rel_path] = {"id": siblings[lp.name]["id"], "sha256": sha}
                return "skipped"
            res = cli.upload(lp, parent_id=parent_id, mime_type=_mime_for_file(lp))
            with lock:
                file_map[rel_path] = {"id": res["id"], "sha256": sha}
            return "uploaded"

        if not force and prev and prev.get("sha256") == sha and prev.get("id"):
            return "skipped"

        existing_id = prev.get("id") if prev else None
        if not existing_id:
            siblings = _children_by_name(parent_id)
            if lp.name in siblings and siblings[lp.name].get("mimeType") != FOLDER_MIME:
                existing_id = siblings[lp.name]["id"]

        mime = _mime_for_file(lp)
        if existing_id:
            res = cli.update(existing_id, lp, mime_type=mime)
            with lock:
                file_map[rel_path] = {"id": res.get("id") or existing_id, "sha256": sha}
            return "updated"
        res = cli.upload(lp, parent_id=parent_id, mime_type=mime)
        with lock:
            file_map[rel_path] = {"id": res["id"], "sha256": sha}
        return "uploaded"

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        future_map = {
            pool.submit(_sync_one, rel, lp, pid, oim): rel
            for rel, lp, pid, oim in tasks
        }
        for fut in as_completed(future_map):
            rel = future_map[fut]
            try:
                outcome = fut.result()
                if outcome == "uploaded":
                    uploaded += 1
                elif outcome == "updated":
                    updated += 1
                else:
                    skipped += 1
            except Exception as exc:
                errors.append({"file": rel, "error": str(exc)})

    _save_state(state)
    return {
        "root_folder_id": root_id,
        "drive_url": f"https://drive.google.com/drive/folders/{root_id}",
        "uploaded": uploaded,
        "updated": updated,
        "skipped": skipped,
        "total_considered": len(tasks),
        "errors": errors,
    }


def _normalize_output_filename(name: str, *, is_gdoc: bool = False) -> str | None:
    """Return canonical filename (`00_scout.json` or `.json.txt`) if `name` is a known stage output."""
    cleaned = name.strip()
    if cleaned in KNOWN_STAGE_OUTPUTS:
        return cleaned
    if cleaned.endswith(".txt") and cleaned[:-4] in KNOWN_STAGE_OUTPUTS:
        return cleaned
    if is_gdoc:
        stem = cleaned[:-5] if cleaned.endswith(".json") else cleaned
        if stem in KNOWN_STAGE_STEMS:
            return f"{stem}.json"
    return None


def _parse_flat_output_drop(name: str, *, is_gdoc: bool = False) -> tuple[str, str] | None:
    """Match flat drops like `<slug>.00_scout.json` or `<slug>_00_scout.json` directly inside `outputs/`."""
    cleaned = name.strip()
    m = re.match(
        r"^([a-z0-9_]+)[._-](00_scout|01_extractions|02_hub_draft|03_audit_draft|04_hub_revised|05_audit_revised)(?:\.json(?:\.txt)?)?$",
        cleaned,
    )
    if not m:
        return None
    slug, stem = m.group(1), m.group(2)
    if not is_gdoc and not (cleaned.endswith(".json") or cleaned.endswith(".json.txt")):
        return None
    return slug, f"{stem}.json"


def pull_outputs_from_drive(
    *,
    workbench_dir: Path = WORKBENCH_DIR,
    client: DriveBackend | None = None,
    folder_name: str = DEFAULT_DRIVE_FOLDER_NAME,
) -> dict[str, Any]:
    """Pull newly dropped agent JSON outputs and updated shift logs from Google Drive."""
    cli = client or GDriveCLI()
    state = _load_state()
    root_id, folders = _ensure_root_and_top_folders(cli, state, folder_name=folder_name)
    pulled_map: dict[str, str] = state.setdefault("pulled", {})

    pulled_outputs: list[str] = []
    pulled_logs: list[str] = []
    skipped = 0
    errors: list[dict[str, str]] = []

    def _signature(row: dict[str, Any]) -> str:
        return f"{row.get('md5Checksum') or ''}|{row.get('modifiedTime') or ''}|{row.get('size') or ''}"

    def _fetch_file(row: dict[str, Any], local_target: Path) -> bool:
        fid = row["id"]
        sig = _signature(row)
        if local_target.exists() and pulled_map.get(fid) == sig:
            return False
        if row.get("mimeType") == GDOC_MIME:
            cli.export(fid, local_target, fmt="txt")
        else:
            cli.download(fid, local_target)
        pulled_map[fid] = sig
        return True

    # 1. Scan Drive `outputs/` (supports nested `outputs/<slug>/<stage>.json` + flat drops + Google Docs)
    outputs_children = cli.list_children(folders["outputs"])
    for child in outputs_children:
        cname = str(child.get("name") or "")
        cmime = str(child.get("mimeType") or "")
        try:
            if cmime == FOLDER_MIME:
                slug = cname
                for item in cli.list_children(child["id"]):
                    if item.get("mimeType") == FOLDER_MIME:
                        continue
                    norm = _normalize_output_filename(
                        str(item.get("name") or ""),
                        is_gdoc=(item.get("mimeType") == GDOC_MIME),
                    )
                    if not norm:
                        continue
                    dest = workbench_dir / "outputs" / slug / norm
                    if _fetch_file(item, dest):
                        pulled_outputs.append(f"outputs/{slug}/{norm}")
                    else:
                        skipped += 1
            else:
                flat = _parse_flat_output_drop(cname, is_gdoc=(cmime == GDOC_MIME))
                if not flat:
                    continue
                slug, norm = flat
                dest = workbench_dir / "outputs" / slug / norm
                if _fetch_file(child, dest):
                    pulled_outputs.append(f"outputs/{slug}/{norm}")
                else:
                    skipped += 1
        except Exception as exc:
            errors.append({"drive_item": cname, "error": str(exc)})

    # 2. Pull updated shift logs (`claude_log.md`, `gemini_log.md`) from Drive `logs/`
    for row in cli.list_children(folders["logs"]):
        lname = str(row.get("name") or "")
        if lname not in ("claude_log.md", "gemini_log.md"):
            continue
        try:
            dest = workbench_dir / "logs" / lname
            if _fetch_file(row, dest):
                pulled_logs.append(f"logs/{lname}")
            else:
                skipped += 1
        except Exception as exc:
            errors.append({"drive_item": f"logs/{lname}", "error": str(exc)})

    _save_state(state)
    return {
        "root_folder_id": root_id,
        "drive_url": f"https://drive.google.com/drive/folders/{root_id}",
        "pulled_outputs": pulled_outputs,
        "pulled_logs": pulled_logs,
        "skipped_unchanged": skipped,
        "errors": errors,
    }


async def run_sync_cycle(
    db: AtlasDB,
    store: DossierStore,
    *,
    workbench_dir: Path = WORKBENCH_DIR,
    client: DriveBackend | None = None,
    folder_name: str = DEFAULT_DRIVE_FOLDER_NAME,
    auto_publish: bool = True,
    min_publish_score: float = 80.0,
) -> dict[str, Any]:
    """Full 5-hour bridge cycle: Drive pull -> workbench advance -> Drive push."""
    cli = client or GDriveCLI()
    pull_res = pull_outputs_from_drive(workbench_dir=workbench_dir, client=cli, folder_name=folder_name)
    adv_res = await advance_workbench(
        db,
        store,
        workbench_dir=workbench_dir,
        auto_publish=auto_publish,
        min_publish_score=min_publish_score,
    )
    push_res = push_workbench_to_drive(workbench_dir=workbench_dir, client=cli, folder_name=folder_name)
    return {
        "drive_url": push_res["drive_url"],
        "pull": pull_res,
        "advance": adv_res,
        "push": push_res,
    }


def drive_sync_status() -> dict[str, Any]:
    state = _load_state()
    rid = state.get("root_folder_id")
    return {
        "folder_name": state.get("folder_name", DEFAULT_DRIVE_FOLDER_NAME),
        "root_folder_id": rid,
        "drive_url": f"https://drive.google.com/drive/folders/{rid}" if rid else None,
        "tracked_folders": len(state.get("folders") or {}),
        "tracked_pushed_files": len(state.get("files") or {}),
        "tracked_pulled_files": len(state.get("pulled") or {}),
        "updated_at": state.get("updated_at"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="nosology-drive-sync",
        description="Google Drive Sync Bridge for the Nosology Atlas Dual-Agent Workbench",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_boot = sub.add_parser("bootstrap", help="Create Nosology_Atlas_Workbench on Google Drive and upload initial files")
    p_boot.add_argument("--force", action="store_true", help="Re-upload files even if SHA-256 hash matches local cache")
    p_boot.add_argument("--all-packets", action="store_true", help="Mirror all 71 packet folders instead of the rolling 24-diagnosis window")

    sub.add_parser("pull", help="Pull new outputs/ and logs/ from Google Drive into handoff/workbench/")

    p_push = sub.add_parser("push", help="Push changed QUEUE, prompts, and active packets/ to Google Drive")
    p_push.add_argument("--force", action="store_true", help="Force re-upload all coordinator files")
    p_push.add_argument("--all-packets", action="store_true", help="Mirror all 71 packet folders instead of the rolling 24-diagnosis window")

    p_sync = sub.add_parser("sync", help="Run full cycle: pull -> workbench advance -> push")
    p_sync.add_argument("--no-auto-publish", action="store_true", help="Do not auto-publish ready_to_publish diagnoses")
    p_sync.add_argument("--min-score", type=float, default=80.0, help="Minimum audit score for auto-publish (default: 80.0)")

    sub.add_parser("status", help="Show local Google Drive sync bridge status")

    args = parser.parse_args()

    if args.cmd in ("bootstrap", "push"):
        scouts_window = None if getattr(args, "all_packets", False) else 12
        print(
            json.dumps(
                push_workbench_to_drive(
                    force=bool(getattr(args, "force", False)),
                    scouts_per_agent=scouts_window,
                ),
                indent=2,
            )
        )
        return

    if args.cmd == "pull":
        print(json.dumps(pull_outputs_from_drive(), indent=2))
        return

    if args.cmd == "sync":
        db = AtlasDB()
        seed_atlas_if_empty(db, include_bundled=False, sync_disk=True)
        store = DossierStore()
        res = asyncio.run(
            run_sync_cycle(
                db,
                store,
                auto_publish=not args.no_auto_publish,
                min_publish_score=args.min_score,
            )
        )
        print(json.dumps(res, indent=2))
        return

    if args.cmd == "status":
        print(json.dumps(drive_sync_status(), indent=2))
        return


if __name__ == "__main__":
    main()
