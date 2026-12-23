#!/usr/bin/env python3
"""Small offline template updater. No Hermes imports, hooks, database or network."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import uuid

META = ".template-update"
LOCK = ".template-update.lock"
STATE = META + "/state.json"
MAX_FILE = 1024 * 1024
MAX_TOTAL = 4 * MAX_FILE
MAX_DOCUMENT = 32 * MAX_FILE
MAX_FILES = 128


class UpdateError(Exception):
    """A refusal before content writes, unless status explicitly says interrupted."""


class Interrupted(UpdateError):
    def __init__(self, result):
        self.result = result
        super().__init__(result["error"])


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def parse(data):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise UpdateError("duplicate JSON key")
            result[key] = value
        return result
    try:
        value = json.loads(data, object_pairs_hook=pairs)
        # Escaped lone surrogates must be refused before paths or backups reach the OS.
        json.dumps(value, ensure_ascii=False).encode("utf-8")
        return value
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise UpdateError("invalid JSON document") from exc


def keys(obj, names):
    if not isinstance(obj, dict) or set(obj) != set(names.split()):
        raise UpdateError("unexpected or missing document fields")


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", value):
        raise UpdateError("invalid template/version identifier")


def checksum(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
        raise UpdateError("invalid SHA-256")


def relpath(value, internal=False):
    if not isinstance(value, str) or not value or len(value) > 512:
        raise UpdateError("invalid relative path")
    parts = value.split("/")
    if any(p in ("", ".", "..") for p in parts) or "\\" in value or ":" in value:
        raise UpdateError("unsafe relative path")
    if any(ord(c) < 32 or ord(c) == 127 for c in value):
        raise UpdateError("control character in path")
    if not internal and any(p.casefold().startswith(".template-update") or p.casefold() == ".git" for p in parts):
        raise UpdateError("reserved path")
    return parts


def check_paths(paths):
    seen = set()
    for path in paths:
        relpath(path)
        normalized = unicodedata.normalize("NFC", path).casefold()
        if normalized in seen:
            raise UpdateError("duplicate or case/Unicode-colliding path")
        seen.add(normalized)
    for path in seen:
        if any(path.startswith(other + "/") for other in seen if other != path):
            raise UpdateError("file/directory path overlap")


class Tree:
    """Open each component without following links; writes are relative to dir FDs."""
    def __init__(self, path):
        path = Path(path).expanduser()
        if ".." in path.parts:
            raise UpdateError("parent traversal in explicit root")
        self.path = Path(os.path.abspath(path))
        fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
        try:
            for part in self.path.parts[1:]:
                nxt = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = nxt
        except BaseException:
            os.close(fd)
            raise
        self.fd = fd
        info = os.fstat(fd)
        self.identity = [info.st_dev, info.st_ino]

    def __enter__(self):
        return self

    def __exit__(self, *args):
        os.close(self.fd)

    @contextmanager
    def parent(self, rel):
        parts = relpath(rel, internal=True)
        fd = os.dup(self.fd)
        try:
            for part in parts[:-1]:
                nxt = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = nxt
            yield fd, parts[-1]
        finally:
            os.close(fd)

    def read(self, rel, limit=MAX_FILE, optional=False):
        try:
            with self.parent(rel) as (parent, name):
                fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
                with os.fdopen(fd, "rb") as stream:
                    info = os.fstat(stream.fileno())
                    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_mode & 0o7000:
                        raise UpdateError("not a single-link ordinary file: " + rel)
                    if info.st_size > limit:
                        raise UpdateError("file too large: " + rel)
                    data = stream.read(limit + 1)
                    after = os.fstat(stream.fileno())
                    if len(data) > limit or stamp(info) != stamp(after):
                        raise UpdateError("file changed while reading: " + rel)
        except FileNotFoundError:
            if optional:
                return None
            raise UpdateError("missing file (additions/deletions unsupported): " + rel) from None
        try:
            text = data.decode("utf-8")
        except UnicodeError as exc:
            raise UpdateError("non-UTF-8 file: " + rel) from exc
        if "\x00" in text:
            raise UpdateError("binary file: " + rel)
        return {"text": text, "sha256": sha(data), "mode": stat.S_IMODE(info.st_mode), "stamp": stamp(info)}

    def exists(self, rel):
        try:
            with self.parent(rel) as (parent, name):
                os.stat(name, dir_fd=parent, follow_symlinks=False)
            return True
        except FileNotFoundError:
            return False

    def mkdir(self, rel):
        with self.parent(rel) as (parent, name):
            os.mkdir(name, 0o700, dir_fd=parent)
            os.fsync(parent)

    def replace(self, rel, text, mode, expected):
        """One file replacement, NOT a multi-file atomic transaction."""
        with Tree(self.path) as live:
            if live.identity != self.identity:
                raise UpdateError("root replaced during update")
        require_snapshot(self.read(rel, MAX_DOCUMENT, optional=True), expected, rel)
        with self.parent(rel) as (parent, name):
            temporary = ".template-update-tmp-" + uuid.uuid4().hex
            fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=parent)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(text.encode("utf-8"))
                    os.fchmod(stream.fileno(), mode)
                    stream.flush()
                    os.fsync(stream.fileno())
                require_snapshot(self.read(rel, MAX_DOCUMENT, optional=True), expected, rel)
                os.replace(temporary, name, src_dir_fd=parent, dst_dir_fd=parent)
                os.fsync(parent)
            finally:
                try:
                    os.unlink(temporary, dir_fd=parent)
                except FileNotFoundError:
                    pass
        value = self.read(rel, MAX_DOCUMENT)
        require_snapshot(value, {"text": text, "sha256": sha(text.encode("utf-8")), "mode": mode}, rel)

    def put_json(self, rel, value):
        self.replace(rel, encode(value).decode("utf-8"), 0o600, self.read(rel, MAX_DOCUMENT, optional=True))

    def remove_state(self, expected):
        require_snapshot(self.read(STATE), expected, STATE)
        with self.parent(STATE) as (parent, name):
            os.unlink(name, dir_fd=parent)
            os.fsync(parent)
        if self.exists(STATE):
            raise UpdateError("state deletion not verified")

    def acquire(self):
        fd = os.open(LOCK, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=self.fd)
        with os.fdopen(fd, "wb") as stream:
            stream.write(encode({"pid": os.getpid(), "note": "Do not remove until interrupted operation is inspected."}))
            stream.flush()
            os.fsync(stream.fileno())
        os.fsync(self.fd)

    def release(self):
        os.unlink(LOCK, dir_fd=self.fd)
        os.fsync(self.fd)


def stamp(info):
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns, stat.S_IMODE(info.st_mode)]


def read_document(path):
    path = Path(path).expanduser()
    if ".." in path.parts:
        raise UpdateError("parent traversal in document path")
    with Tree(path.absolute().parent) as tree:
        return tree.read(path.name, MAX_DOCUMENT)


def load_manifest(path):
    snapshot = read_document(path)
    manifest = parse(snapshot["text"])
    keys(manifest, "schema template_id from_version to_version files")
    if type(manifest["schema"]) is not int or manifest["schema"] != 1:
        raise UpdateError("unsupported manifest schema")
    for key in ("template_id", "from_version", "to_version"):
        identifier(manifest[key])
    if manifest["from_version"] == manifest["to_version"]:
        raise UpdateError("versions must differ")
    entries = manifest["files"]
    if not isinstance(entries, list) or not 1 <= len(entries) <= MAX_FILES:
        raise UpdateError("manifest requires 1..128 files")
    for entry in entries:
        keys(entry, "path base_sha256 new_sha256")
        checksum(entry["base_sha256"])
        checksum(entry["new_sha256"])
    check_paths([e["path"] for e in entries])
    return manifest, snapshot


def small(snapshot):
    return None if snapshot is None else {k: snapshot[k] for k in ("sha256", "mode", "stamp")}


def payload(snapshot):
    return None if snapshot is None else {k: snapshot[k] for k in ("sha256", "mode", "text")}


def require_snapshot(actual, expected, rel):
    if payload(actual) != payload(expected):
        raise UpdateError("changed file: " + rel)
    if expected is not None and "stamp" in expected and actual["stamp"] != expected["stamp"]:
        raise UpdateError("stale file metadata: " + rel)


def merge_text(base, local, upstream, scratch):
    executable = shutil.which("git")
    if not executable:
        raise UpdateError("git merge-file unavailable; mixed changes refused")
    with tempfile.TemporaryDirectory(prefix="template-update-merge-", dir=scratch) as directory:
        work = Path(directory)
        for name, text in (("base", base), ("local", local), ("new", upstream)):
            (work / name).write_bytes(text.encode("utf-8"))
        # No repository, hooks, inherited Git config, external merge driver or shell.
        environment = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": directory,
                       "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                       "GIT_CEILING_DIRECTORIES": str(scratch), "LC_ALL": "C"}
        try:
            result = subprocess.run([executable, "merge-file", "-p", "-L", "local", "-L", "base", "-L", "new",
                                     "local", "base", "new"], cwd=work, env=environment,
                                    capture_output=True, timeout=15)
        except subprocess.TimeoutExpired as exc:
            raise UpdateError("git merge-file timed out") from exc
        if result.returncode == 0:
            try:
                text = result.stdout.decode("utf-8")
            except UnicodeError as exc:
                raise UpdateError("merge returned non-UTF-8") from exc
            if len(result.stdout) > MAX_FILE or "\x00" in text:
                raise UpdateError("invalid or oversized merge result")
            return text
        if 1 <= result.returncode <= 127:
            return None
        raise UpdateError("git merge-file failed (code %s)" % result.returncode)


def build_plan(base, current, new, manifest_path, *, locked=False):
    manifest, manifest_snapshot = load_manifest(manifest_path)
    with Tree(base) as b, Tree(current) as c, Tree(new) as n:
        roots = [b, c, n]
        for i, root in enumerate(roots):
            for other in roots[i + 1:]:
                if root.identity == other.identity or root.path in other.path.parents or other.path in root.path.parents:
                    raise UpdateError("base/current/new roots must be disjoint")
        if c.exists(LOCK) and not locked:
            raise UpdateError("locked or interrupted update; manual inspection required")
        state = c.read(STATE, optional=True)
        if state is not None:
            value = parse(state["text"])
            keys(value, "schema template_id version transaction")
            if value["schema"] != 1 or value["template_id"] != manifest["template_id"] or value["version"] != manifest["from_version"]:
                raise UpdateError("current version does not match manifest")
        rows, contents = [], []
        total = 0
        for entry in sorted(manifest["files"], key=lambda e: e["path"]):
            rel = entry["path"]
            before, origin, upstream = c.read(rel), b.read(rel), n.read(rel)
            if origin["sha256"] != entry["base_sha256"] or upstream["sha256"] != entry["new_sha256"]:
                raise UpdateError("manifest checksum mismatch: " + rel)
            if before["text"] == origin["text"] == upstream["text"]:
                change, after = "unchanged", before["text"]
            elif before["text"] == origin["text"]:
                change, after = "upstream-only", upstream["text"]
            elif upstream["text"] == origin["text"]:
                change, after = "local-only", before["text"]
            elif before["text"] == upstream["text"]:
                change, after = "already-new", before["text"]
            else:
                scratch_path = os.environ.get("TMPDIR")
                if not scratch_path:
                    raise UpdateError("set TMPDIR to an existing private scratch directory outside all roots")
                with Tree(scratch_path) as scratch:
                    if any(root.identity == scratch.identity or root.path in scratch.path.parents for root in roots):
                        raise UpdateError("scratch directory must be outside base/current/new")
                    after = merge_text(origin["text"], before["text"], upstream["text"], scratch.path)
                change = "conflict" if after is None else "merged"
            total += sum(len(item["text"].encode("utf-8")) for item in (before, origin, upstream))
            total += 0 if after is None else len(after.encode("utf-8"))
            if total > MAX_TOTAL:
                raise UpdateError("total input/backup size limit exceeded")
            rows.append({"path": rel, "change": change, "base": small(origin), "new": small(upstream),
                         "before": small(before), "before_sha256": before["sha256"],
                         "after_sha256": None if after is None else sha(after.encode("utf-8"))})
            contents.append({"path": rel, "before": before, "after_text": after})
        plan = {"schema": 1, "status": "conflict" if any(r["change"] == "conflict" for r in rows) else "ready", "template_id": manifest["template_id"],
                "from_version": manifest["from_version"], "to_version": manifest["to_version"],
                "roots": {"base": b.identity, "current": c.identity, "new": n.identity},
                "manifest": small(manifest_snapshot), "state": small(state), "files": rows}
        return plan, contents, state


def apply_update(base, current, new, manifest_path, plan_path, plan_sha256):
    checksum(plan_sha256)
    saved = read_document(plan_path)
    if saved["sha256"] != plan_sha256:
        raise UpdateError("plan SHA-256 mismatch")
    expected = parse(saved["text"])
    plan, _, _ = build_plan(base, current, new, manifest_path)
    if encode(expected) != encode(plan) or plan["status"] != "ready":
        raise UpdateError("stale, modified or conflicting plan")
    with Tree(current) as tree:
        tree.acquire()
        started = False
        transaction = uuid.uuid4().hex
        journal_path = META + "/" + transaction + "/journal.json"
        result = {"status": "interrupted", "transaction": transaction, "receipt_sha256": None}
        journal = {"schema": 1, "status": "preparing", "operation": "apply", "completed": [], "attempting": None}
        try:
            fresh, contents, state = build_plan(base, current, new, manifest_path, locked=True)
            if encode(expected) != encode(fresh):
                raise UpdateError("changed after preflight")
            started = True
            if not tree.exists(META):
                tree.mkdir(META)
            tree.mkdir(META + "/" + transaction)
            state_after = encode({"schema": 1, "template_id": plan["template_id"], "version": plan["to_version"], "transaction": transaction}).decode("utf-8")
            receipt = {"schema": 1, "transaction": transaction, "root": tree.identity,
                       "template_id": plan["template_id"], "from_version": plan["from_version"], "to_version": plan["to_version"],
                       "plan_sha256": plan_sha256, "state_before": payload(state),
                       "state_after": {"text": state_after, "sha256": sha(state_after.encode("utf-8")), "mode": 0o600},
                       "files": [{"path": row["path"], "before": payload(row["before"]),
                                  "after": {"text": row["after_text"], "sha256": sha(row["after_text"].encode("utf-8")), "mode": row["before"]["mode"]}}
                                 for row in contents]}
            receipt_path = META + "/" + transaction + "/receipt.json"
            tree.put_json(receipt_path, receipt)
            result["receipt_sha256"] = sha(encode(receipt))
            tree.put_json(journal_path, journal)
            for row in receipt["files"]:
                if row["before"] == row["after"]:
                    continue
                journal.update(status="applying", attempting=row["path"])
                tree.put_json(journal_path, journal)
                tree.replace(row["path"], row["after"]["text"], row["after"]["mode"], row["before"])
                journal["completed"].append(row["path"])
                journal["attempting"] = None
                tree.put_json(journal_path, journal)
            for row in receipt["files"]:
                require_snapshot(tree.read(row["path"]), row["after"], row["path"])
            journal["attempting"] = STATE
            tree.put_json(journal_path, journal)
            tree.replace(STATE, state_after, 0o600, state)
            journal.update(status="applied", attempting=None)
            tree.put_json(journal_path, journal)
            tree.release()
            return {**result, "status": "applied", "version": plan["to_version"]}
        except BaseException as exc:
            if not started:
                tree.release()
                raise
            result["error"] = str(exc) or type(exc).__name__
            journal.update(status="interrupted", error=result["error"])
            try:
                tree.put_json(journal_path, journal)
            except (UpdateError, OSError) as journal_error:
                result["journal_error"] = str(journal_error)
            raise Interrupted(result) from exc


def validate_payload(value):
    keys(value, "text sha256 mode")
    checksum(value["sha256"])
    if not isinstance(value["text"], str) or "\x00" in value["text"]:
        raise UpdateError("invalid backup content")
    data = value["text"].encode("utf-8")
    if len(data) > MAX_FILE or sha(data) != value["sha256"]:
        raise UpdateError("backup checksum or size mismatch")
    if type(value["mode"]) is not int or not 0 <= value["mode"] <= 0o777:
        raise UpdateError("invalid backup mode")


def revert_preflight(tree, transaction, receipt_sha256, *, locked=False):
    if not isinstance(transaction, str) or not re.fullmatch(r"[0-9a-f]{32}", transaction):
        raise UpdateError("invalid transaction ID")
    checksum(receipt_sha256)
    if tree.exists(LOCK) and not locked:
        raise UpdateError("locked or interrupted update; manual inspection required")
    directory = META + "/" + transaction
    document = tree.read(directory + "/receipt.json", MAX_DOCUMENT)
    if document["sha256"] != receipt_sha256:
        raise UpdateError("receipt SHA-256 mismatch")
    receipt = parse(document["text"])
    keys(receipt, "schema transaction root template_id from_version to_version plan_sha256 state_before state_after files")
    if type(receipt["schema"]) is not int or receipt["schema"] != 1 or receipt["transaction"] != transaction or receipt["root"] != tree.identity:
        raise UpdateError("receipt does not belong to this root/transaction")
    for key in ("template_id", "from_version", "to_version"):
        identifier(receipt[key])
    checksum(receipt["plan_sha256"])
    files = receipt["files"]
    if not isinstance(files, list) or not 1 <= len(files) <= MAX_FILES:
        raise UpdateError("invalid receipt files")
    for row in files:
        keys(row, "path before after")
        validate_payload(row["before"])
        validate_payload(row["after"])
        if row["before"]["mode"] != row["after"]["mode"]:
            raise UpdateError("unexpected mode change in receipt")
    if sum(len(row[side]["text"].encode("utf-8")) for row in files for side in ("before", "after")) > MAX_TOTAL:
        raise UpdateError("total backup size limit exceeded")
    check_paths([row["path"] for row in files])
    validate_payload(receipt["state_after"])
    expected_state = {"schema": 1, "template_id": receipt["template_id"], "version": receipt["to_version"], "transaction": transaction}
    if parse(receipt["state_after"]["text"]) != expected_state:
        raise UpdateError("inconsistent receipt state")
    if receipt["state_before"] is not None:
        validate_payload(receipt["state_before"])
        previous = parse(receipt["state_before"]["text"])
        keys(previous, "schema template_id version transaction")
        if previous["schema"] != 1 or previous["template_id"] != receipt["template_id"] or previous["version"] != receipt["from_version"]:
            raise UpdateError("inconsistent previous state")
    journal = parse(tree.read(directory + "/journal.json", MAX_DOCUMENT)["text"])
    keys(journal, "schema status operation completed attempting")
    if journal["schema"] != 1 or journal["status"] != "applied" or journal["operation"] != "apply":
        raise UpdateError("transaction is not a completed apply")
    # Validate every managed file, including unchanged ones, before the first write.
    for row in files:
        require_snapshot(tree.read(row["path"]), row["after"], row["path"])
    require_snapshot(tree.read(STATE, optional=True), receipt["state_after"], STATE)
    return receipt


def revert_update(current, transaction, receipt_sha256):
    with Tree(current) as tree:
        receipt = revert_preflight(tree, transaction, receipt_sha256)
        tree.acquire()
        started = False
        journal_path = META + "/" + transaction + "/journal.json"
        journal = {"schema": 1, "status": "reverting", "operation": "revert", "completed": [], "attempting": None}
        try:
            if receipt != revert_preflight(tree, transaction, receipt_sha256, locked=True):
                raise UpdateError("receipt changed after preflight")
            started = True
            tree.put_json(journal_path, journal)
            for row in receipt["files"]:
                if row["before"] == row["after"]:
                    continue
                journal["attempting"] = row["path"]
                tree.put_json(journal_path, journal)
                tree.replace(row["path"], row["before"]["text"], row["before"]["mode"], row["after"])
                journal["completed"].append(row["path"])
                journal["attempting"] = None
                tree.put_json(journal_path, journal)
            for row in receipt["files"]:
                require_snapshot(tree.read(row["path"]), row["before"], row["path"])
            journal["attempting"] = STATE
            tree.put_json(journal_path, journal)
            before = receipt["state_before"]
            if before is None:
                tree.remove_state(receipt["state_after"])
            else:
                tree.replace(STATE, before["text"], before["mode"], receipt["state_after"])
            journal.update(status="reverted", attempting=None)
            tree.put_json(journal_path, journal)
            tree.release()
            return {"status": "reverted", "transaction": transaction, "version": receipt["from_version"]}
        except BaseException as exc:
            if not started:
                tree.release()
                raise
            result = {"status": "interrupted", "transaction": transaction, "receipt_sha256": receipt_sha256,
                      "error": str(exc) or type(exc).__name__}
            journal.update(status="interrupted", error=result["error"])
            try:
                tree.put_json(journal_path, journal)
            except (UpdateError, OSError) as journal_error:
                result["journal_error"] = str(journal_error)
            raise Interrupted(result) from exc


def output(result, format_name, stream=sys.stdout):
    if format_name == "json":
        print(encode(result).decode("utf-8"), end="", file=stream, flush=True)
    else:
        print("status: " + result["status"], file=stream)
        for field in ("error", "transaction", "receipt_sha256", "version", "from_version", "to_version", "journal_error", "operation_status"):
            if field in result:
                print(f"{field}: {result[field]}", file=stream)
        for row in result.get("files", []):
            print(f"{row['change']}: {row['path']}", file=stream)
        stream.flush()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("plan", "apply"):
        command_parser = sub.add_parser(command)
        for flag in ("base", "current", "new", "manifest"):
            command_parser.add_argument("--" + flag, required=True)
        command_parser.add_argument("--format", choices=("json", "text"), default="json")
        if command == "apply":
            command_parser.add_argument("--plan", required=True)
            command_parser.add_argument("--plan-sha256", required=True)
    revert_parser = sub.add_parser("revert")
    for flag in ("current", "transaction", "receipt-sha256"):
        revert_parser.add_argument("--" + flag, required=True)
    revert_parser.add_argument("--format", choices=("json", "text"), default="json")
    args = parser.parse_args(argv)
    try:
        if args.command == "plan":
            result, _, _ = build_plan(args.base, args.current, args.new, args.manifest)
        elif args.command == "apply":
            result = apply_update(args.base, args.current, args.new, args.manifest, args.plan, args.plan_sha256)
        else:
            result = revert_update(args.current, args.transaction, args.receipt_sha256)
    except Interrupted as exc:
        output(exc.result, args.format, sys.stderr)
        return 3
    except (UpdateError, OSError) as exc:
        output({"status": "refused", "error": str(exc)}, args.format, sys.stderr)
        return 2
    try:
        output(result, args.format)
    except OSError as exc:
        output({**result, "status": "result_delivery_failed", "operation_status": result["status"], "error": str(exc)}, args.format, sys.stderr)
        return 3
    return 2 if result["status"] == "conflict" else 0


if __name__ == "__main__":
    sys.exit(main())
