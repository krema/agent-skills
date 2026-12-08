---
name: agent-instruction-reliability
description: "Diagnoses and repairs observed failures to follow agent, skill, or workflow instructions. Use when a reported skip or misinterpretation has a trace or reproduction. Don't use for generic instruction editing without a concrete failure."
---

# Agent Instruction Reliability

Identify where a required action failed and recommend the smallest supported repair. Apply a repair only when the request authorizes changes.

## Step 1: Locate the failure

1. **Record the contract.** Quote the exact instruction and its version. Identify its source and priority, the task and phase it applied to, and the observable action it required. Compare co-applicable user, project, skill, and runbook guidance for contradictory steps at the point of action. Preserve a user's new directive accurately when it changes an earlier decision. A user's or project's instruction may override a skill default. Approval of one artifact or phase does not by itself approve another.
2. **Inspect the trace.** Check what the agent actually saw at the failure: skill and companion reads, bootstrap or hook output, the payload retained after compaction, selected mode, dispatch prompt, child context, inherited plugins and launch environment, file changes, commands, approvals, and timestamps. Inspect the text actually returned for truncation; a successful read call does not prove delivery. An earlier full read does not prove that the relevant instruction remained available.
3. **Classify the break before changing prose:**

   | Observation | Likely layer to inspect | First check |
   | --- | --- | --- |
   | Skill unavailable or never loaded | Installation, discovery, hook, trigger wording, mode | Skill inventory and invocation trace |
   | Main skill loads but a needed companion fails | Delivered package and resource loader | Actual companion read and delivered revision |
   | Skill loaded but a step was skipped | Ambiguous gate, conflicting instructions, model behavior | Exact step, tool record, and claimed exemption |
   | Child acts without a requirement | Dispatch handoff and context boundary | Compare parent source with child brief |
   | Child repeats the controller workflow | Controller bootstrap or inherited skills/plugins | Actual child context, launch settings, and role routing |
   | Child re-delegates the same task | Worker ownership and host delegation settings | First child actions and repeated task identity |
   | Nested workflow ends without parent's next step | Return path and parent step | Last child action and parent continuation |
   | A cross-skill call is reported as a timeout | Skill invocation versus Task wrapper | Did the target skill actually start? |
   | Work is reported done but missing | Evidence or resume state | Artifact, commit, diff, test, reviewer receipt |
   | Requested tool/action cannot run | Harness, tool contract, or applicable restrictions | Available and permitted tools and platform behavior |

## Step 2: Choose a repair and define its check

Use the branch that matches the first break. If several causes remain plausible, compare what each predicts before choosing a repair. Consult the relevant rows in the [evidence ledger](references/evidence.md) when choosing or justifying a repair. Use the [Superpowers issue index](references/issue-index.md) for a matching Superpowers report or [cross-framework cases](references/cross-framework.md) for a BMAD or Compound comparison.

Before editing, define the check: environment and version, request, applicable instruction, expected action or artifact, and a disallowed result. Include a control where the repair should not fire.

- **Discovery or invocation:** Fix registration, startup, command names, or trigger text and test an actual invocation. Verify needed companion resources through the delivered package; public source presence does not prove delivery. When a tool response or compaction dropped or truncated a needed instruction, recover the relevant step from its versioned source with bounded reads before the dependent action, if accessible. For a skill-to-skill handoff, use the host's documented skill mechanism; if absent, use a compatible in-session route or report that the target was unreachable. Do not present a generic Task wrapper's failure as a failure inside a skill that never started.
- **Gate or priority:** Put the decision at the moment of action: check the applicable user/project preference, then use the default; name what counts as approval and where to stop. If a handoff recommends proceeding while review decisions are pending, check whether the workflow treats those decisions as blockers. Correct a stale recommendation at the handoff and preserve the authorized choices. For a required stop, verify that the downstream action waits. When a nested workflow may edit additional files, compare its planned write targets and resulting diff with the approved scope; use a report-only path for writes outside that scope. If the agent used “simple” or “faster” as an exemption from a required step, make the allowed exceptions explicit. If a rule protects an outcome, check whether an alternate command still violates it; name the protected state rather than only banning one command. Do not add a new permission requirement when the user already authorized that phase.
- **Handoff:** Give the worker the task's relevant requirements, binding global constraints, expected workspace, and report contract. Verify that each referenced brief contains the assigned task and that any generating helper succeeded; an empty failure artifact is not a valid brief. For path-based handoffs, check accessibility and the relevant reads in the child's trace. Keep the child's role distinct from the controller's; inspect inherited skills/plugins and use supported role routing rather than relying only on a text warning. If the child re-enters the same workflow for the same task, state that task's ownership boundary in the dispatch and test the first child action; use a host guard only when the host supports it. Put a nested workflow's return instruction in the surface its actual caller reads. On return, re-read the parent's pending step and apply its result gate before continuing. If a required return is missing or malformed, follow the caller's failure path instead of inferring success from edits or commits.
- **Completion:** When the failure was a skipped review or missing deliverable, make the required evidence inspectable before marking completion. Compare the actual diff and files with the task, not only the worker's claim. If a required receipt is omitted and the receiving reviewer still approves, repair that gate. When tests exercise a stub, check whether the claimed deliverable also requires a production path they never exercised. Distinguish a peer that never started, one that started without a usable result, and one whose result was incorporated; a successful wrapper alone proves none of these. Report uncertain outcomes and let the applicable contract decide whether missing coverage blocks completion. Use the lightest receipt that makes the observed skip visible; repeated review loops or mandatory artifacts for every task need evidence that their cost is justified.
- **Resume:** Bind recovery state to the specific plan or task. If a worker's handle is lost, its liveness is unknown; an empty worker list or commit range does not prove it stopped. Reconcile supported host state or isolate replacement work before allowing another writer in its checkout. A rejected, interrupted or failed launch can already have effects: inspect permitted host state and affected workspaces before claiming nothing ran or relaunching. Preserve partial work; a fixed quiet interval alone does not establish termination.
- **Platform boundary:** Trace dependency resolution and adapter initialization before blaming a model that never received the request; preserve applicable host policy. When a skill cannot enforce a tool behavior, workspace confinement, or mode transition, state the boundary and prefer a host capability or an explicit verification step. If only the worker role cannot persist a required report, an authorized caller can write its returned report through a supported route and verify the file. Do not describe a closed issue as a fix unless a merged/released change or a current reproduction check supports it.

## Step 3: Verify and report

Record each trial's effective configuration, including inherited operator instructions; distinguish the intended repair from other context changes. After the change, inspect the trace or artifacts, not the agent's assertion that it complied. For a skill trigger, observe invocation before the first dependent action; for a gate, observe a stop before downstream work; for a handoff, inspect what the child received and produced. A declared routing choice can test a decision; a required handoff needs a recorded call. A stand-in target proves entry, not completion of the target's work. If only a walkthrough is possible, report the behavior as untested.

Report the observed failure, the supported cause or remaining uncertainty, the proposed or applied repair, and what the check established. Keep unresolved platform or model behavior visible; do not turn a single issue report into a universal rule.

## Error Handling

- **Missing or incomplete trace:** Inspect the available evidence first. Name the missing observation that would distinguish the remaining causes. If it is unavailable, suggest the smallest permitted reproduction or ask for the relevant trace excerpt. Keep the diagnosis provisional.
- **Repair cannot be tested here:** Describe the next observable check and record the actual validation level. A walkthrough can check whether the procedure covers the case; leave behavior marked untested until there is an execution trace.
