---
name: ai-dlc-engineering
description: "Designs and assesses AI-assisted software development lifecycles with bounded work, verification, and measurement. Use when designing or piloting a development process. Don't use for every routine software change."
---

# AI-DLC Engineering

Build the smallest lifecycle that can demonstrate intended behavior, respect actual authority, and learn from delivery outcomes. No reviewed framework is established as universally best. This package is a research-informed design aid, not a production control plane.

## Step 1: Establish the decision

Identify the requested outcome, existing delivery process, task classes, affected users, accountable owner, available checks, and deployment environment. Distinguish **AI used to develop software** from **software containing AI**; the latter needs additional data/model evaluation. Preserve user constraints and authorization already given. A framework-design request does not itself authorize installation, deployment, policy changes, or external messages.

Choose the scope of work before expanding the process:

- For a localized, reversible change with a clear oracle, use a short intent → change → verify → review loop. Reuse existing artifacts and commands. Do not require a new specification, architecture document, agent team, or approval for every step.
- For ambiguous behavior, shared interfaces, security boundaries, migration, or broad impact, resolve the consequential uncertainty and record the necessary contract, impact analysis and verification before implementation.
- For learned product behavior, include the coupled data/model/prompt/environment configuration and evaluations; ordinary coding-agent use alone does not require an MLOps platform.

These are conditional engineering choices informed by P04, P08, P09, P15 and P29. Load [framework.md](references/framework.md) when defining phases, authority, risk routing or an architecture. Load [decisions.md](references/decisions.md) when comparing approaches or changing a material rule.

## Step 2: Construct the lifecycle

1. **Define success and preserve constraints.** Translate intent into observable acceptance, including relevant existing behavior and negative cases. Record unresolved questions as questions, not inferred approval. Use [work-item.md](assets/work-item.md) when an existing ticket does not carry enough context. For a bug fix, a reproducer and compatibility obligations may be sufficient.
2. **Select evidence before scaling execution.** Identify how a wrong result would be detected. Prefer existing executable checks, specification-derived examples, domain constraints and independent observations. Agent-authored tests are useful candidates; passing them alone does not establish independent correctness. When consequential assurance warrants separate test design, derive expectations from the approved contract/public interface before exposing the builder's implementation or rationale, then retain that baseline during implementation-aware strengthening. A different provider alone does not establish better detection (R10). When consequential acceptance relies on agreement, check which material errors both routes could share before crediting independent confirmation (R16, [assurance.md](references/assurance.md)). Add a fault probe, mutation, property or human/domain check when the risk and oracle weakness justify it. P24/P35 simulations support narrow observations, not safety certification.
3. **Bound the assignment.** Specify allowed scope and tools, budgets, checkpoints, stopping conditions and who can decide exceptions. Infrastructure should enforce consequential capability boundaries when available. A prompt, signed report or reviewer persona does not establish that enforcement or factual truth exists. If required enforcement is unavailable, explicitly limit autonomy to what the environment can support.
4. **Provide relevant context and execute.** Supply concise requirements, relevant interfaces, tests, build instructions and rationale. Retrieve detail when needed. Keep decisions and findings durable across sessions. Begin with the simplest sufficient worker arrangement. Add agents, graphs, elaborate schemas or search only for an observed need and evaluate coordination cost; research does not support a mandatory agent count.
5. **Validate and recover.** Run the required checks against the identified candidate and environment. Record commands, results, failures and limitations. On failure, classify implementation defect, oracle defect, runner/fixture failure, stale evidence, missing context or policy conflict. An unexecuted check leaves assurance inconclusive; a reference's unspecified behavior does not become a requirement. Retry only with a concrete hypothesis and within the agreed budget. A weak coder/verifier pair may need a different approach or human help; repeated critique cannot guarantee capability. Preserve original test failures; a locator repair must preserve the intended target and assertion. Do not weaken acceptance or delete findings to obtain a pass.
6. **Review and deliver under actual authority.** Bind the review packet to the candidate and relevant policy/configuration. Distinguish pass, fail and inconclusive. Changed inputs invalidate dependent conclusions; preserve compatible observations where justified. Reviewers should be able to explain consequential behavior, likely failure and recovery. Honor existing merge/release authority and user authorization without inventing extra gates.
7. **Observe and improve.** Where deployment is in scope, define relevant monitoring, rollback/fallback and feedback ownership before promotion. Count accepted outcomes after the applicable delivery gates. Capture total effort, cost, rework and escaped defects. Change policy, context or model/harness only through a reviewed, measured revision.

For selecting capabilities, handoff fields or failure handling, load [toolkit.md](references/toolkit.md). For a concrete review handoff use [review-packet.md](assets/review-packet.md).

When designing or changing a consequential gate, load [assurance.md](references/assurance.md). Check required constraints before convenient shortcuts or scores; test missing, failing, conflicting, stale and replayed evidence. Preserve decisions across restart while refreshing changed-state validation. Measure false holds, stalls and correction cost alongside missed defects, including for deterministic validators. Test scenario expectations and workflow-state lifetime. Count a halt as prevented harm only with applicable defect evidence; track delivered work separately (R07). Source pseudocode and model confidence require validation before becoming controls.

When evaluation reads mutable state, load [oracle-integrity.md](references/oracle-integrity.md). Check the caller and scorer together: a correct verdict can leave corrupted evidence. Exercise state restoration, repeated/order-dependent scoring, exceptions and known-answer controls; a failed detector precondition is unresolved coverage (R04).

When using formal proofs or synthesizing specifications, load [formal-assurance.md](references/formal-assurance.md). Check contract and proof integrity before accepting green results; bind each proof to its actual subject and assumptions. A verified surrogate does not by itself verify the shipped patch. Diagnose weak auxiliary contracts and their dependencies without silently changing approved acceptance (R01–R03).

When generated artifact boundaries are ambiguous/incomplete, structural repair plans guide execution or self-correction preserves a requirement-conflicting choice, load [planning-evidence.md](references/planning-evidence.md). Check the adequacy and actual authority of scope guidance; distinguish realization of a proposed plan from satisfaction of approved behavior. A graph match and nonempty patch alone cannot establish completion (R12/R13). Reopen conflicting choices against actual acceptance, using transparent advisory framing and existing authority (R15).

## Step 3: Evaluate a proposed improvement

Load [pilot.md](references/pilot.md) before claiming that a framework improves speed, cost or quality, including early stopping or intermediate-patch selection. Check replay eligibility and correspondence between the scored and delivered artifact before reusing trajectories (R14). Compare a current baseline with a bounded candidate on comparable tasks and unchanged acceptance. Pin workflow/skill/template revisions alongside model, harness, context, tools, checks and task strata. Include failed and abandoned attempts, setup, validation calls, retries and reviewer effort without double-counting. Set decision thresholds with the owner and local baseline; do not import thresholds or savings from unrelated papers.

For dependent task sequences, sustained maintenance or consequential comprehension/recovery, load [maintenance-evaluation.md](references/maintenance-evaluation.md). Establish relevant prerequisite behavior, retain applicable earlier acceptance and pass unresolved failures to the next worker before relying on prior work. Inspect input/error/fallback contracts and use a representative follow-on change when maintenance is the claimed benefit. Separate inherited incorrectness from difficulty changing a correct implementation; report repaired final success and intervening regressions separately (R05/R11). Assess demonstrated system understanding separately from green tests, static metrics and reviewer seniority; cognitive decay remains unestablished (R06).

The optional [summarize_pilot.py](scripts/summarize_pilot.py) computes descriptive metrics from the documented CSV format. It cannot determine causality, evidence authenticity or release permission. Qualify its output accordingly. The [evaluation cases](evals/cases.md) cover intended behavior; [validation.md](references/validation.md) states what has actually been tested.

For research questions or disputed recommendations, load [evidence.md](references/evidence.md), then inspect the cited version and relevant passage if the decision needs more detail. Do not treat multiple papers repeating one study as independent replication. Preserve counterevidence and distinguish empirical findings, interface facts, engineering inferences and user preferences.

## Step 4: Deliverable

Return a proportionate lifecycle or improvement proposal with the decision it changes, required artifacts and checks, responsible authority, failure/recovery path, evidence basis, uncertainty and pilot plan. Identify what is implemented versus proposed. Do not call a literature-backed design scientifically validated or production-ready without corresponding execution and outcome evidence.

## Error Handling

If a required check cannot run or lacks an independent oracle, report the result as inconclusive and retain the unresolved requirement.
