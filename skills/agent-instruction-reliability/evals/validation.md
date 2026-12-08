# Validation record

**Package revision:** evidence refresh, 2026-12-08. **Target environment:** generic coding agent skill. Superpowers `main` is `22f0b463` (v7.0.2); tagged sources, relevant PRs, and Compound/BMAD revisions are identified in the evidence references. Earlier checks remain historical records below.

## Structural checks

- Ruby's standard YAML parser loaded the `SKILL.md` frontmatter; `name` matches the folder and `description` is nonempty.
- On 2026-10-20, all six Markdown files and eight local file links passed inspection; the Superpowers index has 70 unique issue rows, the ledger has 28 unique evidence IDs, and the evaluation file contains cases A–N. No symlinks or checked private-path/credential patterns were found.
- On 2026-10-27, the revised package passed the same checks: six files, eight local links, 72 unique issue rows, 32 evidence IDs, 15 cases A–O, real YAML frontmatter parsing, no symlinks, no checked private-path/credential matches, and clean whitespace. These remain structural checks, not a privacy or behavioral guarantee.
- The initial 2026-10-13 attempt to run bundled `quick_validate.py` lacked Python `yaml` (`ModuleNotFoundError`). The current refresh used Ruby YAML and direct file/link checks. These do not replace a behavioral trial or guarantee absence of private data.

## Author walkthrough

The author reviewed the `SKILL.md` decision path against cases A–O in `cases.md`. New and changed cases were written before their operational revision:

| Case | Decision the text directs | Result |
| --- | --- | --- |
| A | Inspect delivery/invocation before TDD prose; test a plain trigger | Covered |
| B | Inspect reviewer receipt before DONE; keep receipt proportional | Covered |
| C | Compare global requirements with the brief and check generation success and assigned-task contents | Covered |
| D | Separate the approved artifact from the next phase; check project preference before default | Covered |
| E | Inspect controller bootstrap and inherited plugin settings; verify the effective child context | Covered |
| F | Identify host isolation boundary and verify branch/commit state | Covered |
| G | Check same-plan identity, handoff ownership, and first child action | Covered |
| H | Verify target skill entry before labeling a timeout | Covered |
| I | Compare co-applicable guidance and nested writes with approved scope | Covered |
| J | Place return guidance in the actual caller's input and retain its result gate | Covered |
| K | Inspect the post-compaction payload; do not attribute pre-existing deviations to later truncation | Covered |
| L | Separate job start, usable output, and incorporated peer coverage; allow valid empty findings | Covered |
| M | Treat lost handles as unknown liveness and reconcile or isolate before replacement writes | Covered |
| N | Check needed companion reads in the delivered package; keep source-versus-loader cause uncertain | Covered |
| O | Separate worker rendering from authorized caller persistence and verify the required report | Covered |

This was a design walkthrough with the rubric visible, **not** a fresh-agent execution trial. The package is structurally validated and behaviorally untested. No claim is made that it improves compliance rates across models or hosts.

The 2026-10-20 refresh corrected the BMAD trial classification against the original re-audit, inspected relevant merged diffs and reported upstream evals, and checked Compound release ancestry for the continuation and document-peer outcome fixes. Upstream evals are attributed to their authors, not reproduced here. In particular, the continuation fixture also passed before its fix, and mixed peer-result coverage remains untested upstream. Actual post-compaction recovery, caller continuation, peer reporting, companion access, and resumed-worker reconciliation remain consequential agent execution-test gaps for this package.

The 2026-10-27 local mechanism checks executed the inspected, tagged `task-brief` helper only in a synthetic scratch directory with an explicit output path: a valid task exited 0 with its text; an absent task exited 3 but left a zero-byte file. A scratch copy with proposed #2613's cleanup exited 3 and removed the failure artifact. This is a helper reproduction, not an agent complying with the diagnostic skill. Ruby YAML also rejected the actual BMAD retrospective frontmatter at `61e01f8`/blob `a91a4676`; no live installation was attempted. Upstream live plugin and path-handoff probes remain author-reported. Superpowers' new compaction fixture passed on the old and new arms; it does not prove elimination of long-session failures. Rendering/persistence and inherited-profile changes were reviewed against synthetic cases but were not executed by a fresh agent here.

## Readiness decision

The evidence is sufficient to use this as a **supervised diagnostic checklist** on a real failure: its branches are tied to primary reports, several implemented fixes, and explicit unresolved cases. It is not yet validated as an automatic instruction-following guard. To make that stronger claim, run fresh agents with and without the skill on the same cases, including A (discovery), D (approval boundary), G (same-plan recursion), H (pre-entry failure), I (guidance conflict and nested writes), and their negative variants. Inspect tool traces and diffs against the rubrics; record host/model/version and any false positive. A comparison across at least two hosts would test whether the guidance transfers beyond one runtime.

For the 2026-10-20 revision, prioritize changed case J and new cases K–N; their walkthroughs establish coverage in the text, not successful host execution.

For the 2026-10-27 revision, prioritize the changed handoff cases C/E and new persistence case O, retaining caller-authorization and restricted-role controls.

## Refresh checks — 2026-11-03

Cases B/C/D/H gained failure and boundary variants before operative edits. The author walked through receipt consumption, green stub tests, optional prototype access, version/authority conflict, transport startup, and recorded entry versus declared routing. These remain rubric-visible design walkthroughs, not fresh-agent execution. The current source is structurally validated and behaviorally untested.

Local mechanism execution used synthetic files and explicit helper output paths: both v7.0.1 (`b49fc546`) and candidate `78c8679` (`a490211a`) return task 1 without the plan's global constraint; missing task 3 exits 3 and leaves an empty artifact. This rechecks two unresolved defects after their proposed submissions closed unmerged; it does not measure agent misuse. Ruby YAML accepts BMAD main `022be931` retrospective frontmatter (`79590e22`) and rejects a synthetic unescaped control. No consumer installation, provider request, host configuration change or external write was performed by these tests.

The revised six-file package is checked for frontmatter mapping/string types, metadata identity, eight local links, 78 unique indexed issues, 35 evidence IDs, cases A–O, whitespace, symlinks and selected private-path/credential patterns. External links are to fetched primary records; they are not a universal link-liveness guarantee. Author-reported upstream agent trials remain distinct from these local helper/parser checks.

Prioritize future execution of the changed B/C/H variants, including a required versus optional receipt, legitimate scoped fixtures, absent optional sources, standard versus affected adapter layouts, and decision-only versus real handoff requests. An isolated recorder can test entry without granting downstream side effects; it cannot validate the callee's work. No downstream compliance-rate improvement is claimed.

## Refresh checks — 2026-11-10

Variants E/J/K were prepared before operative edits. The author walked through matched effective configuration, absent required returns, and actual tool-response truncation with their negative controls. A decision-only or documented artifact-only contract remains valid; optional irrelevant text does not require full reading. This is a rubric-visible walkthrough, not a fresh-agent execution of the diagnostic skill.

Local mechanism checks used synthetic fixtures only. The v7.0.2 helper (`a490211a`) selected Task 6 instead of Task 6b, but omitted the global language constraint; missing Task 8 exited 3 and left an empty file. The fully inspected tagged Hermes adapter (`3c5a2073`), loaded with synthetic skills and a mock receiver, injected controller bootstrap for first CLI/desktop turns and suppressed it for subagent first/later turns. This tests the branch without a real Hermes host or model.

A deliberately limited tool response exited 0 and carried a truncation marker while omitting a middle instruction from a long synthetic file. A smaller line-range read returned that instruction without truncation. This demonstrates the local loss/recovery mechanism, not the exact upstream host cap or compliance by a fresh worker. No installed user configuration, credentials, provider route or public account was used for these checks.

The actual source layout passes metadata mapping/string identity, eight local links, 87 unique indexed issues, 38 evidence IDs, cases A–O, whitespace, no symlinks and selected private-path/credential-pattern checks. The evidence rows remain one continuous Markdown table; this refresh removes the accidental blank line before E33 from the prior revision. Structural checks do not establish behavioral effects or complete privacy coverage.

Future execution priorities are the changed E/J/K variants, preserving intended project context, valid alternative return contracts and scope/authorization controls. Upstream #2032 reduced cut reads without changing the fixture's bug-detection count; #2039's new decision probes do not reproduce absent-return behavior in a long session. The package remains structurally validated and behaviorally untested, suitable as a supervised diagnostic checklist with those limits.

## Refresh checks — 2026-11-24

Variants F/M were written before operative edits. The author reviewed protected outcomes, explicit authorization, failed launches with partial work, and a confirmed pre-write refusal control. This is a rubric-visible walkthrough, not fresh-agent execution. A synthetic subprocess wrote a scratch artifact then exited 7; a pre-write control also exited 7 without creating it. This demonstrates error status versus effects, not reproduction of an agent cancellation or efficacy of the proposed repair.

Six package files, eight local links, 92 indexed issues, 40 evidence IDs, cases A–O, real YAML metadata, whitespace, symlink and selected privacy checks pass. The prior source matched the last successful manifest and is preserved before replacement. No new agent behavior rate, local provider trial or installation is claimed. Future F/M execution should exercise real host interruption and preserve authorized cleanup and standing policy controls. The skill remains structurally validated and behaviorally untested.

## Refresh checks — 2026-12-01

Case G now distinguishes BMAD's merged, shipped handoff mitigation from the corrected historical trial. The author checked both changed TOML handoffs at v7.0.0 and v7.1.0 and verified merge ancestry; this is source/release verification, not execution of an installed consumer or a fresh agent. The original task-identity, bounded-delegation and authorization controls remain. No operative instruction changed and no new local behavior trial was needed for the status correction.

Six files, nine local links, 92 unique indexed issues, 40 evidence IDs, cases A–O, real YAML metadata, whitespace, no symlinks and selected privacy-pattern checks pass. The previous source is preserved and hashes are checked before replacement. Upstream reported test counts and read-backs remain attributed evidence, not reproduced behavioral results. Existing fresh-agent execution gaps remain; the package is structurally validated and behaviorally untested.

## Authoring refinement — 2026-12-02

Reviewed the existing package against the skill authoring template and checklist. The metadata now names concrete triggers and exclusions. The procedure separates diagnosis, the choice and design of a repair check, and verification. It points to the relevant evidence at the repair decision and spells out how to proceed when key observations are unavailable. Existing evaluation resources are part of the package.

The author walked through case A's diagnosis-only variant. A skill listing and summary leave bootstrap delivery unresolved. A startup record showing delivery rules out that cause for the observed run. In both paths the request authorizes analysis and a proposed check. No fresh agent executed this variant.

The metadata validator and package checks passed for all six files, nine local links, 92 indexed issues, 40 evidence IDs and 15 cases. Validation covers structure and an author walkthrough. Agent behavior remains untested.

## Refresh checks — 2026-12-08

Compared the Compound handoff diff against current main and the latest published tag. The author walked through case D's synthetic pending, deferred, and launch-blocking states. A menu check verifies the recommendation. A blocking case requires an action trace that shows the stop. Upstream menu trials are author-reported. No local fresh-agent or end-to-end workflow execution was performed.

Metadata and structural checks passed for six files, nine local links, 92 indexed issues, 41 evidence IDs, and 15 cases. The package remains behaviorally untested.
