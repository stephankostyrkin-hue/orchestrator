# Local core and panel with Python stdlib and SQLite

Conditional practices for one Python writer, SQLite operational state and a dependency-free local web panel under a staged mandate.

<a id="одиночный-писатель-под-многопоточным-сервером"></a>
## Single writer with a threaded server

Stdlib `ThreadingHTTPServer` uses a thread per request. A default shared `sqlite3` connection can fail with «SQLite objects created in a thread can only be used in that same thread». For the shared connection use `check_same_thread=False` and guard the whole command path with one Store `threading.RLock`. Unlocked use interleaves transactions.

<a id="идемпотентность--полный-конверт-в-журнале"></a>
## Full response envelope for replay

With `command_id UNIQUE`, persist the complete original response envelope including `status` on first execution. On replay return it with `"idempotent_replay": true`. Persisting only result loses status; recomputing status can diverge from the original response.

<a id="целостность-append-only-журнала"></a>
## Append-only journal integrity

Hash each event as `sha256(prev_hash | event_id | type | payload)`. Validate the chain on open and fail closed on corruption. Corrections and reversals append `event.corrected` or `compensation.*`; expose no log update/delete methods.

<a id="безопасность-путей-экспорта"></a>
## Export path safety

Reject absolute paths, `~`, `..` segments and NUL. Resolve the joined path with `os.path.realpath` and require containment under `base + os.sep`. A lexical prefix alone misses symlink destinations.

<a id="формы-тестов-которые-окупаются"></a>
## Useful checks

- Add `sys.path.insert(0, os.path.dirname(__file__))` before sibling helper and package imports when required. Run `python3 -m unittest discover tests` from the suite and repository root to catch import order issues.
- Restart: close the store, reopen the same file and check state and idempotent replay.
- In a test copy corrupt integrity with direct `UPDATE events` and verify detection.
- Exercise a test panel with multiple HTTP requests: create, duplicate and external operation in the allowed environment. Shut down the temporary server. Unit success alone misses threading failures on later requests.
- Match forbidden phrases and word forms instead of substrings: «норма» also matches «нормальны» and can reject supportive text.

<a id="область-и-пределы"></a>
## Applicability and limits

A single SQLite object with RLock covers only its designed in-process route. Account separately for multiple processes, transactions and connection lifetime. A verified alternative such as separate connections with correct transactions may fit a new project. A hash chain requires a trusted baseline; defending against a full rewrite needs a protected anchor. String containment alone does not remove all filesystem races; choose access by risk.

The tests are examples for separately authorized development. Do not bypass excluded tests. Authorize creating the server, installation, service changes and data writes separately as applicable.
