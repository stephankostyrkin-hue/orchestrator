> Portable reference for 0.1.1. Use `terminal` only within authorized scope. Apply/revert under this release is synthetic only. Real project updates require a separate request.

# Two optional read-only tools

`rule_duplicates.py` finds possible duplicate rules. `context_weight.py` measures selected text and compares sizes with a saved report. Both use Python's standard library without Hermes, legacy plugin, network, model calls, dependency installation, or automatic fixes.

## Commands

Set `SKILL_DIR` to the installed skill directory and `PY` to available Python. `INPUT` must be an explicitly authorized file and `BASELINE` an existing saved JSON report. Keep stdout separate from input and baseline.

```sh
"$PY" -B "$SKILL_DIR/scripts/rule_duplicates.py" --json "$INPUT"
"$PY" -B "$SKILL_DIR/scripts/context_weight.py" --json "$INPUT"
"$PY" -B "$SKILL_DIR/scripts/context_weight.py" --json --compare "$BASELINE" "$INPUT"
```

## Input limits

- Pass only explicit regular UTF-8 `.md`, `.markdown`, or `.json` files, case-insensitive. No directory scans, neighboring files, link traversal, or automatic project loading.
- Relative paths are process-relative. An absolute path is permitted as explicit selection. Count each resolved absolute path once. Use concrete names because the shell can expand wildcards.
- Symlinks in any path component, directories, special files, invalid encoding, and files over 8 MiB are rejected. Bounded reads still apply if a file grows after sizing. Uses POSIX `O_NOFOLLOW`/`O_NONBLOCK`; tested on macOS, with no Windows support claim.
- This is not an OS sandbox and does not guarantee protection from concurrent replacement of a parent directory. Use stable permitted inputs. Do not pass secrets or personal files.
- Data goes to stdout and errors to stderr. `--json` changes the successful report only. Invalid inputs return short diagnostic text and no substantive report.

## Similar rules: R2

Markdown extraction recognizes regular paragraphs and bullet or numbered items with continuations. Blank lines, headings, and new items end a block. ATX headings and single-line Setext headings with `===` or `---` underlining are excluded. Fenced code begins with at least three backticks or tildes; an unclosed fence excludes the remainder. The extractor intentionally does not interpret complex containers, tables, HTML, and multi-line Setext headings.

JSON accepts an array of strings and objects or an object with a `rules` array. Rule objects have exactly one string field named `text`, `compila`, or `rule`. Optional `status` and `scope` can be strings or null. Example:

```json
{"rules": [
  {"text": "Разрешено менять настройки сервиса", "status": "accepted", "scope": "local"},
  {"compila": "Не разрешено менять настройки сервиса", "status": "cancelled", "scope": "global"}
]}
```

The parser rejects duplicate keys, invalid containers and types, and excessive nesting. Empty Markdown or JSON arrays are permitted, while a zero-byte JSON file is invalid. Empty rule text is ignored. Reject over 1,000 nonempty rules before pairwise comparison.

The algorithm lowercases and replaces punctuation with spaces, then uses the larger Jaccard coefficient for sets of words and adjacent word pairs. The fixed candidate threshold is 0.6. This is a borrowed small string heuristic without a semantic model or calibration on the real corpus.

JSON returns `rule_count`, `candidates`, and general `warnings`. Each `left` and `right` contains original text, absolute source, inclusive `line_start` and `line_end`, `status`, and `scope`. JSON sources also get an exact `pointer`. Markdown preserves a heading in `section`, while status and scope stay null. Pair order follows file and rule order. `score` is 0..1, and `kind` is always `lexical_candidate`.

Review negation, status, scope, and exceptions manually. `negation_mismatch` detects a difference in a small set of lexical cues only. Revoked rules remain visible with their status, and different statuses receive a warning. The tool does not merge or delete entries or decide whether a rule is active.

Exit codes: **0** no candidates, **1** candidates to review, **2** argument, read, format, or limit error. Code 1 is expected for a demonstration with matches.

## Text weight and comparison: R4

`bytes` is exact source UTF-8 length. `characters` counts Python Unicode code points, including CRLF as two. `lines` follows `str.splitlines()`: CRLF is one separator, LF and CR and Python's other standard separators are supported. An empty file has zero lines. A nonempty final line is counted even without a newline. A final separator adds no extra empty line.

Sections recognize ATX levels 1–6 and single-line Setext levels 1–2 outside fenced code. The prologue has `title=null` and `level=0`. Each section begins with its heading and ends at the next heading of any level, including the Setext underline when applicable. Parent sections exclude child sections. Section counts sum exactly to file counts and file counts to totals. An empty file has no sections. For `.json` the utility measures original text without compacting or following references. It does not validate JSON under measurement, unlike prior reports used as baselines.

`estimator.approximate=true` uses `ceil(characters / 4)`; empty input gives zero. This crude estimate can be especially inaccurate for Cyrillic. No tokenizer or model is loaded. Each aggregation level is rounded from its character total; rounded section estimates can sum to a different file estimate. Do not interpret it as actual provider usage, repeated context, cache use, charges, or savings.

`--compare previous.json` reads only the selected schema-1 `context_weight` report with the same estimator. The utility checks container shapes, types, nonnegative counts, unique paths, and consistent sums and nonoverlapping sections. Invalid, incompatible, or incomplete baselines return code 2.

Every `delta` is current minus baseline. Match files by stored absolute path and sections by `(title, level, occurrence)`. A move reports `removed` plus `added`; a heading rename gives two section entries. No path from the previous report is opened. Results include total, per-file, and per-section changes and `added`, `removed`, `changed`, and `unchanged`. These compare size and structure, so different text of identical length can remain `unchanged`. Exit 0 means measured or compared regardless of growth. Exit 2 means error. Growth is a violation only if it breaches a separately agreed budget.

## Статус проверки

Контрольные суммы и объём синтетических проверок 0.1.1 указаны в docs/developer-checks.json исходного комплекта версии 0.5.0. Работа в среде получателя требует отдельной проверки.
Future verification requires a separate request and task-owned synthetic files in an authorized scratch directory. It does not establish model behavior.
