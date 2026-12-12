# Content review and plan

## Review a mixed folder

1. Start with an inventory and a queue. Cluster likely project files, numbered downloads, versions and companion sets. Use the user's categories and existing folders when confirmed. A new destination can be a proposed root such as a named archive, with paths relative to it. Keep the suggested hierarchy small and add subfolders where they make retrieval easier.
2. Process batches by format or probable project. Use local text extraction, OCR, image contact sheets, archive indexes and selected media excerpts as appropriate. Record what you saw in each file or a verified identical group. Verify important details in the original where previews or OCR leave them uncertain. Prefer opening a bounded excerpt first. For large inputs, save the inventory and append decisions after each batch, keeping unfinished rows pending. Reconcile live paths and identities against the saved inventory on resume. Reassess files changed since the snapshot and add new files only if they fit the agreed scope.
3. For likely duplicates, group equal sizes, obtain content hashes for the relevant selection and byte-compare before suggesting removal. Compare distinct versions using discriminating fields. Examples include invoice number and issue date, drawing revision and dimensions, spreadsheet schema and covered period. Check that the retained copy fits the destination and retains relevant metadata and references. Keep close matches and uncertain variants when no removal is justified.
4. Compose the proposed source-to-target mapping. Use explicit destinations for moves and archives. Keep originals or leave genuinely blocked files in place. Preflight target parents, existing files, case and Unicode collisions, and groups with sidecars or relative references. If an occupied path cannot be resolved safely, defer that action or propose a distinct destination and record why. Do not execute a dry-run plan.

## Plan record format

Use UTF-8 JSON Lines. Each row has an unchanged inventory `path`, a `status` and the fields for that status. The plan applies to one declared destination root. Use forward slashes and paths relative to the declarative root in `destination`. Store the root and source next to the plan in its human-readable summary.

| Status | Fields | Meaning |
| --- | --- | --- |
| `reviewed` | `basis` (`content`, `verified-duplicate` or `metadata`), brief `evidence`, `reason`, `action` (`keep`, `move`, `archive` or `trash`) | A decision based on an actual check. Use `metadata` for an explicitly requested rule-based plan. Use `destination` for moves and archives. |
| `blocked` | `reason` | The file stays in place. Name the concrete blocker and next check if available. |
| `pending` | optional `reason` | Work remains. Missing decisions also count as pending. |

A `verified-duplicate` row records the byte comparison in `evidence` and the retained inventory path in `retained_path`. The retained row must have a content-based keep, move or archive decision. Use `trash` only for a proposed removal supported by the evidence and requested scope. The report preserves the distinction between candidate and authorized action.

```json
{"path":"scan.pdf","status":"reviewed","basis":"content","evidence":"Page 1 identifies an installation guide for the kitchen tap.","reason":"Keep with the matching kitchen documents.","action":"move","destination":"House/Kitchen/scan.pdf"}
{"path":"locked.zip","status":"blocked","reason":"Encrypted archive. Leave in place until its contents or backup purpose can be confirmed."}
```

Run from the skill folder. For an explicitly requested rule-based plan, add `--rules-only`.

```sh
python3 scripts/check_plan.py inventory.jsonl plan.jsonl
```

Exit 0 means the plan accounts for the inventory, including explicit blockers. Exit 2 means valid but unfinished, including scan errors. Exit 1 means invalid input. The output shows counts and errors. The checker verifies the shape and internal consistency of the plan. It cannot verify the evidence, infer authorization, inspect real destinations or assert that files are safe to remove. A move-ready plan still requires checking the actual filesystem and dependencies. Save a concise summary with the plan. Include any blockers, skipped entries, scan errors, projected actions and the next batch or check if unfinished.
