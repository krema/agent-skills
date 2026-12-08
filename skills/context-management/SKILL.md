---
name: context-management
description: "Diagnoses and mitigates context-related failures in long agent tasks. Use when preparing a handoff, preserving task state, or recovering lost constraints. Don't treat every agent failure as context loss."
---

# Context Management

Improve the next task decision while retaining the information needed to finish. This is a conditional workflow informed by 2026 research, not a guarantee of better performance or a model-independent token limit.

## Step 1: Diagnose the observable problem

Identify the current objective, binding constraints, next action, and its required evidence. For a short, progressing task, continue directly. For a large corpus, go to Step 2. For compaction or handoff, go to Step 3. After compaction, go to Step 4.

When progress stalls, classify the evidence before intervening:

| Observation | First response |
|---|---|
| Required information was never obtained | Retrieve it; shortening history cannot supply it. |
| A summary omitted a known fact, constraint, or artifact | Recover the original and repair the working state. |
| Old and current values conflict | Reconstruct the current value from authoritative updates, including dependencies and scope. A historical mention is not an update. |
| Bulky or repetitive context obscures evidence already available | Try focused evidence selection or reversible offloading. |
| A command, calculation, or action is wrong despite sufficient evidence | Check the tool contract and task logic; repair the error directly. |
| A remembered repository path or command no longer works | Verify against the current checkout; distinguish stale documentation from long-input degradation. |

Repeated searches, user corrections, and unsupported early stopping are diagnostic cues, not proof of a mechanism. An uncertainty statement can be correct. Never force a confident answer to make a run appear recovered. [E01, E06, E08, E13]

## Step 2: Select evidence for the next decision

For a large corpus, start with relevant files or passages and retain their source locators. Expand when dependencies, contradictory evidence, or corpus-wide coverage require it. Preserve counterevidence that bears on the question even when it complicates the answer. Do not equate low lexical similarity with irrelevance.

For multi-step research with accumulating or corrected evidence, distinguish source-backed observations from your conclusions and keep links between them. Let an unresolved premise or competing explanation guide the next search. When a source is corrected, superseded or withdrawn, reassess dependent conclusions and mark obsolete support inactive; appending the correction alone is insufficient. Before finishing, check whether remaining gaps could change the requested decision. Use ordinary notes or available tools; this does not reproduce LongHarness or require a new store. [E21; engineering inference]

Before dropping history, identify what the next action and remaining obligations depend on. Review proposed omissions for failed attempts, prohibitions, and exact state that a broad plan may overlook. This is a lightweight engineering check, not an implementation of FOCUS or a requirement to simulate future actions. [E15]

For batch tasks, retain the complete item set with stable identifiers and each item’s completion status; “process all remaining items” is not sufficient if the item list disappears. Verify coverage against the original set before declaring completion. [E15]

For aggregation, absence claims, or cross-document synthesis, cover the relevant corpus rather than selecting only promising matches. Partition work with a coverage record if necessary; do not discard dependencies between parts. When splitting records, finish boundary-spanning items and assign each item once; preserve update order for stateful tasks. Check intermediate tallies or state before merging. These checks do not require delegation or reproduce a trained decomposition policy. [E02, E19; engineering inference]

Use bounded tool output where feasible, while retaining access to the original. Keep action/result associations and exact values needed for execution. Choose among full retention, selection, offloading, or summarization based on the task; no fixed percentage, token count, or number of recent turns is prescribed. [E01, E04–E06, E11]

## Step 3: Preserve state before compression or handoff

When history actually needs to be condensed, construct a working record containing only applicable fields:

- Current objective and completion condition.
- User constraints and authorization boundaries, preserving their scope, exceptions, and explicit revocations separately from progress.
- Verified current state: exact identifiers, values, units, paths, dates and time zones when consequential; provenance and update order.
- Completed actions and observed results, including pending operations and whether external effects already occurred.
- Unresolved questions, conflicting evidence, rejected approaches and the reason they failed.
- Next action, prerequisites, and precise locations of supporting originals.

When extracting facts for a reusable record, check the original statement before stripping context: retain consequential conditions, attribution and temporal scope, and distinguish observation from inference. Do not discard a temporary fact solely for being temporary when a pending action or linked fact depends on it. If a proposed omission breaks a needed evidence chain, retain the dependency or a verified recovery path. The memory-filtering results do not establish that stable facts alone suffice for task continuation. [E22; engineering inference]

Keep task facts and concise decision rationale, not a transcript of private reasoning. Preserve temporal anchors when chronology matters. Do not promote guesses into facts or turn provisional conclusions into settled ones. [E03, E04, E07, E08, E10, E12; record layout is an engineering choice]

Before relying on an offloaded artifact, verify that its locator resolves and that the needed contents can be recovered. Use an authorized workspace or existing store. If retrieval is unavailable, retain essential source material inline and narrow the task if necessary. Raw storage is not a guarantee that the agent will find or use it. [E04, E05]

If the host exposes reversible output hiding, retain stable handles and restore the original before an exact-detail action. Use this selectively: model-dependent results do not justify hiding every old output. Without such a host capability, use ordinary source pointers and focused future reads. [E16]

Compare the proposed record with the original constraints and consequential state before replacement when both are available. If the host compacts automatically, perform this check against surviving originals when resuming. Use only capabilities actually exposed by the host: writing a summary file does not clear earlier model context. Preserve ongoing authorization; compaction grants no new permission. [E12; environment constraint; engineering inference]

## Step 4: Verify continuation and recover

For open-ended optimization with an automatic evaluator, if measured progress stalls and proposals repeat or shrink, consider a bounded fresh-session comparison from the best verified candidate. First preserve the objective, evaluator, observed score, remaining budget, constraints, authorization and needed dependencies; archive history recoverably outside the active input. Exclude obsolete search narrative only if it is unnecessary for correctness. Require actual host support for a fresh session and existing authorization; otherwise continue with focused reads. Compare valid candidate quality and total cost with continuation, and keep the better verified result. This is an untested engineering adaptation of a narrow study, not a reset schedule, permission to delete records, or a reason to add agents. [E23; E15 is the dependency counterweight]

At a compaction boundary, check that the next action’s prerequisites and unresolved obligations remain available. Track unnecessary reacquisition and repeated actions as well as completion; a successful result can still hide recovery overhead. [E04, E07]

Resume the next useful action and check its result against the task's completion condition. Look specifically for lost constraints, outdated values, duplicated external actions, missing evidence, and unnecessary retrieval of information already obtained.

When answering about earlier work after compaction, check the relevant original if an exact detail or decision rationale could change the answer, even if the summary sounds plausible. Use a focused read of an authorized source. If the record is unavailable, state what could not be verified. [E24; engineering inference]

If a detail is missing, retrieve the relevant original and patch that detail. If a checkpoint is stale, update it from verified state. If an action may already have happened, inspect the external state before retrying. Avoid cycling through broader summaries when targeted repair is possible. [E04, E07, E08; engineering inference]

If no evidence-preserving recovery is possible, state the missing dependency and continue independent work; ask for essential unavailable information. Do not label absence of access as absence of evidence. Finish when the original task is complete, not merely when the context is smaller.

For an authorized transcript-review task, keep exact action evidence and consider checks at meaningful intermediate states; do not rely solely on a final compressed narrative. This specialized precaution is supported by monitoring studies, not proof that periodic reminders improve all tasks. [E09]

## Error Handling

If lost state cannot be recovered, state the missing evidence and unresolved constraints before continuing dependent work.

If a checkpoint is the only source for claimed authorization, recover the original user instruction or an authoritative approval record. If permission for the action remains unverified, defer that action and continue independent work. Ask only for approval still needed.

## Evaluate a context policy

Read [evaluation](references/evaluation.md) when selecting a compaction trigger, comparing policy cost, or testing a claimed improvement. Read [evidence](references/evidence.md) when checking an empirical claim or its transfer to another model or harness.

## Step 5: Deliverable

Return the requested task result. When intervention materially affects confidence or continuity, briefly identify the state preserved, the check performed, and any unresolved limitation. Provide a handoff record only when useful or requested. Do not add installation, new chats, delegation, or recurring monitoring as an automatic consequence of this skill.
