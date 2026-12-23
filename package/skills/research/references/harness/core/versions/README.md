# Rule versions (core/versions/)

For an authorized persistent rule change, follow POLICY.md §14.
1. Record the observed defect (`note`, `defect_class`) in changes.jsonl.
2. Identify cases where the old rule fails and the new rule passes.
3. Put the exact old and new wording in `before_after`.
4. Record the rollback in `rollback` and preserve the original in old/POLICY-vN.md.

Use the change format in contracts/entities.md, relative to the harness root. Create changes.jsonl and old/ in the recipient's project only on an authorized rule change. The distribution contains no author's personal rule history.
