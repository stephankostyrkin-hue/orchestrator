---
name: grounded-citations
description: Cite verifiable sources inline using [n].
license: MIT
metadata:
  tags: '["Research", "Citations", "Grounding", "Sources", "Web", "Reports"]'
  category: research
  related_skills: '["arxiv", "pdf", "youtube-content"]'
  version: 1.2.0
  author: Hermes Agent + Teknium
  platforms: '["linux", "macos", "windows"]'
  portable-edition: project-orchestrator-0.4.8
---
## Portable edition

This edition removes personal details from the procedures. Installation and transfer of the author's permissions are separate. Original attribution, version, and license are retained in metadata. Install only on the recipient's explicit command using the selected active profile's supported mechanism. Check for an existing skill of the same name and preserve it unless replacement is authorized. Follow technical approvals and stop dependent work on denial. Before updating, compare versions and preserve local additions. Disable through the skill manager after checking its current help, without deleting project data.

Example commands, tests, recovery, database access, schedules, and background processes describe methods. The current task and its restrictions govern execution. Respect bans on tests, installation, or publication. Use supported history search. Direct database reads require separate authorization and cannot bypass a tool denial. Optional neighboring skills and research-harness are outside this folder. If unavailable, use a sufficient available route, disclose the limitation, and avoid inventing files or services. Resolve local `references/` and `scripts/` from this skill's root.
Example first request: «Подготовь ответ с проверяемыми источниками и отдельным реестром цитат в каталоге этой задачи».

# Grounded Citations

Every claim taken from an outside source gets an inline numbered citation and a
`Sources:` list, Perplexity-style. A ledger script owns the `url → [n]` mapping
so the numbers and URLs come from retrieval, never from memory — the model only
ever emits small integers it was handed.

For high-stakes work the same ledger doubles as a fact-checking chain: verbatim
quotes are attached to each source (rejected unless they literally appear in
the fetched page text), claims from model knowledge are flagged `[unverified]`,
and `verify --evidence` fails any draft whose cited sources carry no evidence.

This skill covers answers in chat, written documents (markdown, PDF, docx,
slides), and research reports. It does not cover academic BibTeX pipelines —
for conference papers use the `arxiv` skill, which this skill
feeds (see `references/citation-formats.md`).

## When to Use

Use whenever an answer or artifact rests on information you fetched rather than
knew:

- Research, comparisons, news summaries, "what is the current state of X"
- Any deliverable you write to disk that quotes, paraphrases, or reports
  outside facts — reports, briefs, docs, decks, wiki pages
- Fact-finding where the user will want to check your work
- Multi-source synthesis where conflicting sources must be attributed

Skip inline citations when the retrieval is incidental to another task — a
quick syntax/version lookup mid-coding, casual conversation, creative writing.
Mention a URL only if the user would plausibly want the link.

## Portable tools, citations and storage

Use the receiving host's real retrieval and file tools; the named `web_*`/browser APIs below are examples, not required Hermes calls. Native citation syntax and higher-priority source rules of the host take precedence over the numeric chat format; preserve a source ledger for file deliverables and an explicit mapping to native source identifiers without emitting an incompatible Sources block. Do not claim that `sources.py` verifies native citation tokens.

For portable or parallel work, select an explicit task-local ledger in the permitted stable output area and pass `--ledger` before the subcommand on every invocation. The fallback `$HERMES_HOME` path below is a legacy default, not an instruction to create a Hermes profile outside Hermes. Reset only a new task-owned ledger, never another task's shared state. No Python/execution permission means a manual source ledger with retrieved URLs/locators, evidence and stable IDs is the permitted fallback; label script verification NOT_RUN and do not claim equivalent automatic validation.

## Prerequisites

None beyond the standard toolset. `scripts/sources.py` is stdlib-only Python 3.
Retrieval comes from whatever is configured: `web_search`, `web_extract`,
`browser_navigate`, or `terminal` (curl, CLIs).

Select a task-local ledger explicitly with `--ledger <path>` (preferred) or `HERMES_CITATION_LEDGER`. Legacy default when neither is supplied: `$HERMES_HOME/cache/citations/ledger.json` (profile-aware only in a supporting Hermes environment).

## How to Run

```bash
# Set this to the actual installed skill directory, including any category.
SKILL_DIR="<absolute-path-to-installed-grounded-citations>"
S="$SKILL_DIR/scripts/sources.py"
# Existing authorized output directory; choose a new ledger for a new task.
LEDGER="<absolute-path-to-task-output>/citations-ledger.json"
# python3 below means the verified available Python 3 interpreter.

python3 "$S" --ledger "$LEDGER" reset                                  # start a clean ledger
python3 "$S" --ledger "$LEDGER" add https://example.com/a --title "A"  # prints: [1]
python3 "$S" --ledger "$LEDGER" add https://example.com/b --title "B"  # prints: [2]
python3 "$S" --ledger "$LEDGER" list                                   # ledger table
python3 "$S" --ledger "$LEDGER" render                                 # Sources: block
python3 "$S" --ledger "$LEDGER" verify draft.md                        # catch bad citations
```

`add` is idempotent and URL-normalized: the same page always returns the same
id within a ledger, so ids stay stable across many search/extract rounds.

## Quick Reference

| Action | Command |
|---|---|
| Fresh ledger for a new task | `sources.py reset` |
| Register a source, get its id | `sources.py add <url> [--title T]` |
| Register several at once | `sources.py add <url1> <url2> ...` |
| Register from JSON tool output | `sources.py ingest results.json` |
| Attach verbatim evidence to a source | `sources.py quote <id> --text "exact wording" --from page.txt` |
| Show ledger | `sources.py list [--json]` |
| Render the Sources block | `sources.py render [--style markdown\|plain\|footnotes\|bibtex\|evidence] [--only 1,3]` |
| Render only what a draft cites | `sources.py render --cited-in draft.md` |
| Rewrite a draft's Sources block in place | `sources.py render --replace-in draft.md` |
| Check a draft's citations | `sources.py verify draft.md [--strict] [--min-coverage 0.6] [--evidence]` |

## Procedure

① **Reset the ledger** at the start of a task that will produce a grounded
answer or document. Skip the reset when continuing work whose ids are already
in a draft — reusing the ledger keeps the numbering stable.

② **Register every source at retrieval time.** After each `web_search` /
`web_extract` / `browser_navigate` / fetch, pass the URLs to `sources.py add`
(or pipe the raw JSON through `sources.py ingest`). Do this *before* writing
prose. Registering later, from memory, is the failure mode this skill exists to
prevent.

When saving source snapshots, distinguish original response bytes from extracted,
normalized or redacted text. Record `raw_response_sha256` and `snapshot_sha256`
with their scopes and computation times; keep any existing version identifier
explicitly scoped rather than silently reinterpreting it. Validate the saved
snapshot against its own hash. A hash computed after review establishes the
current snapshot, not unchanged content since retrieval; disclose that limitation
when original response bytes or their original snapshot hash were not retained.

③ **Write cite-while-drafting.** Place the bracketed id(s) immediately after
each sentence the source supports:

```
Ice floats because it is less dense than liquid water.[1][2]
```

- No space before the bracket; each id in its own brackets.
- Max 3 ids per sentence. Cite per sentence, not one dump at the end.
- Only ids the ledger returned. Never invent an id or a URL.
- Claims from your own knowledge get no citation.
- Conflicting sources: present both readings, each with its own id.
- Quote exact figures, dates, and names as the source states them; flag gaps
  explicitly ("no source found for X") instead of smoothing them over.

④ **Append the Sources block** with `sources.py render --cited-in <draft>` so
the id → URL mapping is generated mechanically from the ledger, not retyped.
For non-markdown targets pick the matching `--style` and follow
`references/citation-formats.md` for placement (footnotes in docx, endnotes in
PDF/LaTeX, a Sources slide in decks, per-page source lists in wiki output).

⑤ **Verify before delivering** — `sources.py verify <draft>` exits non-zero on
unknown ids, on a Sources block that disagrees with the ledger, or (with
`--min-coverage`) on prose that is too thinly cited. Fix and re-run.

⑥ **Chat answers** follow the same steps with the draft in your reply: register
sources, cite inline, end with the rendered `Sources:` list. For a short answer
you may render the block from `sources.py render --only <ids>` instead of
writing to a file. Even in a follow-up, expose the source mapping for that
answer instead of leaving bare numbers that require an earlier artifact. If the
follow-up makes a more specific claim about a skill's actions or permissions,
register and cite the actual skill or referenced implementation, not just the
root README used in the earlier overview.

## Multi-Platform Sweeps

"What are people saying about X" / "research X across the web" is not one
`web_search`. Fan out across source types, collect in parallel, then synthesise
with every claim attributed to the platform it came from:

| Source type | Route | What it adds |
|---|---|---|
| Open web | `web_search` → `web_extract` | official docs, articles, announcements |
| Community discussion | `reddit-reading` (`search`, `thread`) | real user experience, complaints, workarounds |
| Blogs / releases / changelogs | `rss-feeds` (`read`, `discover`) | dated primary posts, version history |
| Video | `youtube-content` | walkthroughs, demos, talks |
| Code | `terminal` with `gh search repos` / `gh search issues` | implementations, open bugs |
| X/Twitter | `xurl` (needs API access) | announcements, developer chatter |

The `reddit-reading` and `rss-feeds` skills are optional and not included here. If absent, use an adequate authorized retrieval route or state the exact coverage gap. Installation requires a separate applicable instruction and a command verified against the receiving host's current supported manager; do not assume Hermes CLI, install automatically or bypass security checks.

Register every URL from every route in the ledger as it arrives (step ②). Keep
opinion and measurement apart: a Reddit thread is evidence that users *report*
something, not that it is true; pair it with a primary source or label it as
sentiment. Report per-platform coverage gaps ("Reddit search returned nothing
newer than March") rather than silently narrowing to what worked.

## Fact-Checking Mode

For work where the reader must be able to check the chain — medical, legal,
financial, safety, disputed claims, or when the user asks for fact-checking —
upgrade from citations to evidence:

① **Attach a verbatim quote per source.** After extracting a page, save its
text to a file and attach the sentence(s) that carry each claim:

```bash
python3 "$S" --ledger "$LEDGER" quote 1 --text "Ice is about 9% less dense than liquid water." --from page1.txt
```

The quote is rejected unless it appears verbatim in the evidence text
(insensitive to whitespace, case, and markdown markup — inline links like
`_[ERAP1](https://…)_` in extracted text match the plain prose a reader sees),
so a paraphrase or misremembered figure cannot masquerade as evidence.
Copy-paste from the fetched text; never retype. Quote the sentence as the
reader sees it — the matcher sees through the extractor's markup for you, so
you don't have to reproduce link syntax or escaped asterisks in your quote.

② **Flag model-knowledge claims with `[unverified]`.** A load-bearing claim
you could not source gets an explicit marker instead of a citation:

```
The refactor likely predates the 2.0 release.[unverified]
```

`verify --min-coverage` counts `[unverified]` sentences as covered — the goal
is declared provenance for every claim, not a citation on every sentence.
If a key claim can be checked, check it; `[unverified]` is for what genuinely
cannot be, and a fact-check deliverable dominated by `[unverified]` markers
should say so in its summary.

③ **Cross-check disputed facts against a second independent source.** When two
sources disagree, cite both readings with their own ids and quotes, and say
which you weight and why. One source is reporting; two independent sources are
corroboration.

④ **Verify with the evidence gate and render the evidence block:**

```bash
python3 "$S" --ledger "$LEDGER" verify report.md --evidence --min-coverage 0.5
python3 "$S" --ledger "$LEDGER" render --style evidence --replace-in report.md
```

`--evidence` fails the draft if any cited source has no attached quote. The
`evidence` render style prints each source's quotes beneath its URL, so the
deliverable shows claim → source → exact supporting text with nothing taken on
faith. Use `--replace-in <draft>` to rewrite an existing Sources block in place
(idempotent — safe to re-run after attaching more quotes); `--cited-in` prints
to stdout instead. Both emit the heading `## Sources` (`--style plain` emits
`Sources:`).

**What `--min-coverage` counts.** Coverage is
`sentences with declared provenance / prose sentences`. A prose sentence is a
non-empty line fragment of 4+ words after the Sources block, headings (`#`),
table rows (`|`), and fenced code are dropped; blockquote markers are stripped.
Provenance is declared by either a `[n]` citation or an `[unverified]` marker,
so a sentence carrying both counts once. Run `verify` without a threshold first
and read the `info: stats:` line to see the counts before picking a number.

## Pitfalls

- **Registering after writing.** The ledger must be populated from tool output,
  not reconstructed from the draft — that reintroduces exactly the hallucinated
  -URL risk the numbering removes.
- **Renumbering mid-task.** Never hand-edit ids in a draft. Ids are ledger
  identities; if a draft cites `[4]`, `[4]` must stay that source. Run `reset`
  only between tasks.
- **Retyping URLs into the Sources block.** Always `render`. A hand-typed URL
  is an unverified claim.
- **Citing a search snippet as if you read the page.** A `web_search`
  description supports only what it literally says. Cite the extracted page
  when the claim needs the body — `web_extract` it first.
- **Search-only retrieval backend.** If `web_extract` reports that the configured
  backend cannot extract URL content, use an available URL-open retrieval tool
  or fetch the official text endpoint, then use the browser if needed. Do not
  change the user's retrieval configuration just to complete a citation task,
  and do not silently treat a search snippet as a successfully opened page.
- **Over-citing.** Three ids on a sentence is the ceiling; a citation on every
  clause makes text unreadable and hides which source carries the load. Put
  separately cited sentences on separate Markdown lines for `sources.py`: its
  line-based sentence splitter may combine sentences after a `.[n]` suffix.
  Re-run the same check after formatting; do not weaken it or change supporting
  sources merely to obtain PASS. Do not add irrelevant prose just to consume a
  registered-but-unused source number.
- **Branch is not release.** Label comparisons based on `main`, `next`, preview
  or development docs as such. Follow a documented repository move and verify
  the intended canonical source; a recent fetch, a README roadmap date or a
  redirect does not establish the currently installed or stable release.
- **Citing the ledger in code/config artifacts.** Source comments belong in
  prose deliverables and doc headers, not inside generated code.
- **Mutable implementation reports.** Fix a documentary cutoff with capture time, release version and input hashes before publishing an explanation. If a row-map or delta report changes during assembly, read the affected newer reports and retire superseded gaps; an unchanged main report is not necessarily the newest state. Freeze the cited input text with the deliverable so a later edit cannot silently change its evidence.
- **Author status is not acceptance.** Count statuses from individual rows and compare the aggregate before quoting totals. Keep implementation labels, test executions, installed releases, real effects and owner acceptance separate; rows may retain evidence from different releases.
- **Host versus extension capabilities.** A missing call or tool in a project plugin does not prove that its host lacks the capability. For memory or learning gaps, check the host's current official provider interface before recommending a custom replacement. Keep documented host support, locally enabled configuration and verified end-to-end use separate.
- **Multiple files are not independent corroboration.** Treat reports from the same author and HTML/raw views of the same primary document as shared provenance, not independent witnesses.
- **Parallel subagents.** Working directories and files may or may not be shared; establish this explicitly. Use one coordinator as the ledger writer and have branches return URLs/evidence, then assign final IDs before synthesis. The bundled lock is best-effort and can time out, so a shared path is not a concurrency guarantee. If branch-local ledgers are used, reconcile URLs and remap IDs centrally before merging prose; never concatenate colliding numbers.
- **Quoting from a snippet instead of the page.** Evidence quotes must come
  from the extracted page text, not a search-result description — `web_extract`
  first, save the text, then `quote --from` that file.
- **Paraphrasing into `quote --text`.** The verbatim check will reject it; the
  fix is to find the actual sentence, not to reword until something matches.
- **Using `[unverified]` as an escape hatch.** It marks the rare claim that
  genuinely cannot be sourced; if most sentences carry it, the task needed more
  retrieval, not more markers.
- **Hand-editing the Sources block.** Use `render --replace-in <draft>`; slicing
  the file yourself risks a stale or duplicated block that `verify` then flags.

## Verification

```bash
python3 "$S" --ledger "$LEDGER" verify report.md --strict --min-coverage 0.5
```

Green means: every `[n]` in the draft exists in the ledger, the Sources block
lists exactly the cited ids with the ledger's URLs, and the cited share of
source-bearing sentences meets the threshold. Read the warnings even when the
exit code is 0 — uncited registered sources usually mean a claim lost its
attribution during editing.
