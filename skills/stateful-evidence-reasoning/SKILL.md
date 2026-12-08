---
name: stateful-evidence-reasoning
description: "Tracks source-linked evidence, revisions, calculations, and unresolved gaps across large or conflicting corpora. Use when retrieval or version changes could alter a conclusion. Don't impose a multi-step evidence ledger for a straightforward single-source answer."
---

# Stateful Evidence Reasoning

Use this workflow when the answer depends on evidence found across multiple searches, documents, versions, or calculations. For a straightforward question answered by one inspected passage, cite that passage directly and keep the workflow light. This skill adapts the **reasoning practice** in LongHarness; it does not provide that paper's controller, EvidenceBank API, or measured performance gains.

## Step 1: Work from the decision

1. State the requested answer, relevant period, population, definitions, units, and output format. Identify the facts whose absence or correction could change it.
2. Search for those facts in the available corpus. Treat search results as leads; inspect the underlying passage, table, or original artifact before using a statement as evidence. Preserve a locator a reader can revisit (document and page, section, line, or stable URL).
3. When the work spans several interactions, keep a compact working record with two distinct parts:
   - **Evidence:** an ID, narrowly worded source statement, locator, applicable date/units/qualifiers, and `active`, `superseded`, or `retracted` status.
   - **Conclusion:** established claims and tentative hypotheses linked to active evidence IDs, plus open gaps phrased as facts that could change the answer.
   Use the available notes or files; no special storage system is required. Do not promote an inference, search snippet, or unsupported recollection into the evidence record.
   If retrieved notes or summaries repeat the same source statement, link them to its original evidence ID instead of counting them as independent support. Retain distinct details needed for the task.
4. Choose the next search or read because it could resolve a material open gap, distinguish competing explanations, or check a fragile source value. After reading, add only source-faithful statements. When an inspected source establishes a correction or retraction for the same scope, mark the affected entry superseded or retracted, retain the prior record, link the change to its source and any replacement, and revisit dependent conclusions and calculations. If the sources disagree and neither establishes a correction, keep both and qualify the unresolved conflict. A later date alone does not establish a correction.
   When asked what the overall evidence or corpus supports, check opposing findings and relevant source groups before generalizing. Report coverage limits and scope the conclusion to inspected evidence when coverage is incomplete. Accurate citations alone do not establish representativeness.
5. For derived answers, record the formula and each operand's active evidence ID, period, and unit. Check that the operand matches the inspected source; use a deterministic calculation tool when useful. If a parsed table, scan, or chart is ambiguous and the original is available, check the original representation.
6. Before answering, follow every material claim and operand back to active source evidence. Resolve gaps that could change the result within the authorized time and access. If a material conflict or missing source remains, give a qualified answer or ask for the specific missing choice. Cite the inspected sources and state consequential uncertainty.

Stop searching when the material gaps are resolved, or when additional available searches are unlikely to change the answer within the task's constraints. Do not impose the paper's fixed turn, search, or token budgets on a different environment.

## When the loop stalls

- If two sources disagree, check whether period, definition, revision status, or units explain the difference. Keep both statements and the unresolved distinction until it is settled.
- If a citation cannot be reopened or a value cannot be verified beyond a snippet, label it unverified and avoid presenting it as established evidence.
- If a correction affects a prior calculation, recompute from active operands before finalizing.

Load [the evidence assessment](references/evidence.md) when adapting this workflow to another environment or making performance claims. Use [the evaluation cases](evals/cases.md) to test changes to its decision rules.

## Error Handling

If a source or conflicting value cannot be verified, retain the unresolved gap and qualify the affected conclusion.
