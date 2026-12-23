> Portable reference for 0.1.1. Run commands through `terminal` only within authorized scope. Apply/revert under the current distribution is synthetic only. Real project updates require a separate request.

# R5: Safely update a small text template

Standalone `scripts/template_update.py` requires Python 3.10+, its standard library, and macOS/POSIX. Use installed `git merge-file` when both sides changed a file. The updater does not import Hermes or legacy plugins, use a database, network, hooks, background services, or run automatically.

## Supported inputs

- Three explicitly selected disjoint directories: `base` original template, `current` user project, and `new` new template. Saved plans and global settings do not supply roots.
- Existing regular UTF-8 files without NUL. Up to 128 paths, 1 MiB per file, and 4 MiB combined for all three inputs and merged outputs. JSON documents are capped at 32 MiB.
- Every listed path must exist in all three roots. Adds, deletes, and moves are unsupported. Unlisted files are neither read nor changed.
- The utility preserves text bytes and ordinary current POSIX permissions. Inodes, timestamps, owners, ACLs, and extended attributes are outside the guarantee. Do not update files with important ACLs, xattrs, or resource forks.
- Reject any symlink component in roots, files, plan, manifest, and backup. Also reject hard links, special files, setuid/setgid/sticky bits, traversal, absolute and Windows-like paths, control characters, duplicates, Unicode/case collisions, and file nesting. `.git` and `.template-update*` are reserved.
- For merging set `TMPDIR` explicitly to an existing authorized private scratch directory outside base/current/new. No personal author path is needed. Temporary copies go there and are removed after normal merging. Git runs without a shell from scratch outside the repository, with a cleaned environment and without global or system configuration.

## Manifest

Supply one JSON document outside the managed set. Only these fields are allowed. Unknown fields, duplicate keys, invalid types, and invalid hashes are rejected.

```json
{
  "schema": 1,
  "template_id": "synthetic",
  "from_version": "1",
  "to_version": "2",
  "files": [
    {
      "path": "AGENTS.md",
      "base_sha256": "64 lowercase hex characters from base/AGENTS.md",
      "new_sha256": "64 lowercase hex characters from new/AGENTS.md"
    }
  ]
}
```

Example checksums describe the format only. Hash raw bytes without a `sha256:` prefix. Versions and `template_id` are 1–80 ASCII characters. Start with a letter or digit, and use letters, digits, dot, underscore, and hyphen thereafter. The two versions must differ. The utility uses the supplied pair without semantic version ordering.

Without `.template-update/state.json`, `from_version` is the operator's statement about base provenance. When state exists, its template_id and version must match the manifest. Verify the base rather than inventing state.

## Commands

Select `PY`, `SCRIPT`, `BASE`, `CURRENT`, `NEW`, `MANIFEST`, and `PLAN` explicitly. Keep the plan outside the project. Personal smoke fixtures and evidence are omitted. These are command examples and were not run for this revision.

```sh
# PY is available Python 3.10+; SKILL_DIR is the installed skill directory.
SCRIPT="$SKILL_DIR/scripts/template_update.py"
# SCRATCH_DIR is an existing authorized directory outside BASE/CURRENT/NEW.
export TMPDIR="$SCRATCH_DIR"

"$PY" -B "$SCRIPT" --help
"$PY" -B "$SCRIPT" plan --base "$BASE" --current "$CURRENT" --new "$NEW" --manifest "$MANIFEST" > "$PLAN"
"$PY" -B "$SCRIPT" plan --base "$BASE" --current "$CURRENT" --new "$NEW" --manifest "$MANIFEST" --format text

# Review the plan before saving its SHA. Never recompute it from a suspiciously changed plan.
PLAN_SHA=$("$PY" -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$PLAN")
"$PY" -B "$SCRIPT" apply --base "$BASE" --current "$CURRENT" --new "$NEW" --manifest "$MANIFEST" --plan "$PLAN" --plan-sha256 "$PLAN_SHA"

# Save TRANSACTION and RECEIPT_SHA from successful apply outside the project.
"$PY" -B "$SCRIPT" revert --current "$CURRENT" --transaction "$TRANSACTION" --receipt-sha256 "$RECEIPT_SHA"
```

`plan` writes to stdout only. It defaults to JSON, and `--format text` gives a human-readable report. Save the JSON for apply. Redirection into `current` would write via the shell and is prohibited. A conflict gives JSON `status=conflict` with exit 2. External temporary merge files do not change the target.

File classes: `unchanged`, `local-only`, `upstream-only`, `already-new`, `merged`, and `conflict`. Plans record SHAs for baseline, local, new, and resulting bytes, source and manifest metadata, root device/inode identity, and expected version state. Saved plans do not contain absolute paths with authority over writes.

Exit 0 means ready/applied/reverted. Exit 2 means refusal, conflict, or invalid CLI input. Exit 3 means interruption after write preparation or `result_delivery_failed`. On result delivery failure, inspect `operation_status`; the apply may have succeeded. Errors go to stderr and results to stdout. If both are missing, inspect files and journal before retrying an effect. All commands support `--format text`.

## Apply

1. Verify the SHA of exact plan bytes. Rebuild the plan from explicit CLI roots and manifest, then compare the complete canonical JSON including types and source metadata. A changed saved path or content does not direct the writer.
2. Reject the entire set on any conflict or changed input. Run a full preflight before locking and repeat it under an exclusive lock.
3. Before changing files, save `.template-update/<transaction>/receipt.json` with before/after content, hashes, modes and version state, project identity, and plan SHA. The immutable operation receipt doubles as the backup. Return the receipt SHA to the caller.
4. `journal.json` stores direction, status, `completed`, and `attempting`. Record intent before each replacement. Write via an adjacent unique temp file, fsync, recheck expected content, `os.replace`, fsync the directory, and read the result.
5. Verify the complete output before changing state.json, marking applied, and removing the lock. A conflict detected before writes leaves the version unchanged.

A SHA checks integrity against a separately retained value and is not a publisher signature. Authenticity fails if the same attacker can change the manifest, plan, backup, and supplied hashes. Use trusted directories and CLI arguments. Input JSON and paths are validated separately.

## Revert

Supply explicit current, the 32-character transaction ID, and the separately saved receipt SHA. Arbitrary backup paths are unsupported. Revert validates receipt schema, all paths and hashes, root identity, completed apply, current files, and version state, then repeats checks under the lock. Any subsequent local edit, including on the last listed item or a file apply did not change, rejects revert before the first write and leaves files and version intact.

Restore previous content for changed files, then version state last and byte-for-byte. If state.json did not exist before the first apply, revert removes only the state.json created then and returns the original declared version. Backup and journal remain.

## Concurrent writers and failure recovery

The lock uses `O_EXCL`. A second instance fails immediately. Normal success or preflight refusal removes the lock. On detected partial failure, preserve lock, backup, and an `interrupted` journal. If journaling fails, the CLI reports `journal_error` and leaves the latest saved entry.

A multiple-file update is not atomic. Automatic rollback and resume are unsupported because they could overwrite another writer. After failure some files can be old and others new. Version can already be updated when status is interrupted. Interrupted revert may leave the new version without establishing consistency.

SIGKILL or outage may prevent recording interrupted. The lock and latest preparing/applying/reverting/applied journal remain. A gap exists between replacing a file and recording completed. `attempting` does not prove replacement failed. fsync reduces risk and cannot guarantee all disk/OS failures. Real power loss was not tested.

1. Do not remove the lock or retry automatically. Check the original writer actually stopped. Its PID can be reused.
2. Preserve the affected directory separately. Check the receipt against the earlier saved SHA, inspect the journal, and compare actual files with receipt before/after bytes. No final SHA means the backup needs independent manual validation. A self-computed hash does not establish provenance.
3. If a file matches neither state, treat it as a new local edit and preserve it. Check the entire scope before choosing to restore every before or finish every after. Reconcile version last.
4. Only after manual integrity checks and preservation of original evidence may an authorized operator remove a stale lock and make a new plan. No hidden `--force` or automated recovery command exists.

The lock coordinates only copies of this utility. It does not stop editors, sync services, or hostile writers with the same rights. Descriptor-relative reads with `O_NOFOLLOW` and rechecks handle ordinary symlink swaps. They cannot isolate hostile concurrent directory renames or writes in the window before replacement. Stop other writers during apply/revert. Windows, network filesystems, and hostile multi-user directories are unsupported.

## Происхождение и проверка

Личные тестовые пакеты, smoke-пример и отчёты доноров не включены. Из прежней реализации заимствованы классификация изменений, git merge-file, резервная копия и fail-closed-проверки; SQLite, событийная система, неполный откат с игнорированием ошибок и повышение версии при конфликтном revert не перенесены. Исторические тесты на синтетике проверяли CLI, не поведение навыка.

## Статус адресной редакции 0.1.1

05.11.2026 при статическом ревью найден путь, на котором экранированный непарный суррогат из JSON мог дойти до кодирования пути или резервного текста и вызвать необработанный UnicodeEncodeError. В `parse` добавлена строгая проверка кодируемости всего разобранного JSON в UTF-8 внутри существующего перехвата UnicodeError, до передачи данных файловым операциям. В каталоге также исправлены аргументы отката: используются transaction ID и SHA квитанции, не план.

Контрольные суммы и объём синтетических проверок 0.1.1 указаны в docs/developer-checks.json исходного комплекта версии 0.5.0. Работа в среде получателя требует отдельной проверки.

The synthetic checks do not authorize apply or revert on a real project.
