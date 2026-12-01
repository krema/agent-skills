# Capability toolkit and failure handling

Choose capabilities by a current bottleneck, using existing tools first. This is an interface-level toolkit, not a recommendation to purchase particular products.

| Need | Capability and minimum contract | Evidence of usefulness |
|---|---|---|
| Intent ambiguity | Versioned task/specification with examples, constraints and owner | Reviewer distinguishes correct behavior and a realistic wrong alternative |
| Context gaps | Search/retrieval with source locator, revision, access scope and freshness | Relevant fact found at reasonable cost; stale or inaccessible facts visible |
| Runaway work | Harness budgets, checkpoint and stop/escalation mechanism | Failed runs stop; unfinished work and findings survive restart |
| Privilege boundary | Broker/sandbox/SCM control appropriate to action | Unauthorized operation rejected independently of model instructions |
| Weak test evidence | Test runner plus independent oracle, fault probes/property checks where warranted | Test fails for a relevant seeded fault and passes for intended behavior |
| Security defects | Suitable static/dependency/secret checks and triage | Confirmed actionable findings distinguished from tool warnings |
| Stale assurance | Candidate/configuration/policy binding and dependency invalidation | Evidence for the old subject cannot authorize the new one |
| Review bottleneck | Small reviewable changes and evidence packet; queue/capacity visibility | Lower rework or waiting without more escaped defects |
| Cross-repository impact | Dependency inventory and ownership/merge order | Affected consumers and relevant integration checks identified |
| Resource cost | Task-level accounting for inference, tools, CI and people | Descriptive accepted-outcome metrics include failures and setup |
| Operational uncertainty | Relevant telemetry, rollout/fallback/rollback and owner | Outcome detected and recovery rehearsed at appropriate consequence |
| Blocking or inconsistent assurance | Required/optional evidence policy, branch tests, current subject and correction owner | Required failures retained; false passes/holds, timeouts, stalls and adjudication visible |
| Unreliable generated scope or summaries | Source-linked intent, explicit inferred proposals, artifact-role adequacy and disagreement retention | Missing necessary companions remain visible; proposed restrictions do not create authority; minority findings and qualifiers survive summarization |

## Minimum handoff fields

Reuse host equivalents rather than adding a second source of truth:

- Work identity and revision; source/owner; acceptance and preserved behavior.
- Candidate revision or artifact digest and the relevant environment/configuration.
- Check identity/version, subject, observed result, provenance and limitations.
- Open findings with disposition, decision owner and supporting resolution evidence.
- Budget/progress state and next concrete action after interruption.
- Actual authority for any consequential promotion, with scope and validity.

The [work item](../assets/work-item.md) and [review packet](../assets/review-packet.md) are fillable aids. They do not grant permissions or prove authenticity.

For consequential gate implementation, use [assurance.md](assurance.md) and the optional [gate observation template](../assets/gate-observations.csv). Model confidence, coverage or a printed formula requires calibration and semantic checks before becoming a release rule.

## Failure classification

| Observation | Action | Completion/failure signal |
|---|---|---|
| Required behavior unclear | Ask owner or narrow to authorized discovery | Decision or explicit limited scope recorded |
| Check fails on candidate | Diagnose and test one concrete correction | Relevant check plus regression checks pass, or budget/escalation reached |
| Check also fails on unchanged baseline | Investigate environment/oracle; retain failure visibility | Failure explained with evidence; required assurance still unresolved until fixed or legitimately excepted |
| Agent changes acceptance to get green | Restore contract and seek behavior decision if needed | Intended failing example retained and correctly handled |
| New candidate/model/prompt/check/policy | Invalidate dependent conclusions; reuse only compatible facts | Current applicable evidence and current decision exist |
| Agent cycles with no new evidence | Stop retrying; reduce task or change capable method | Useful diagnosis and resumable artifacts delivered |
| Token/carbon budget exhausted | Stop/defer optional work or seek an authorized budget decision | Required checks remain required; no implicit release |
| Agents make incompatible edits | Resolve ownership and integration against shared contract | Combined candidate verified; no credit for separate green branches |
| Scanner raises a possible issue | Triage severity, reachability and affected behavior | Confirmed defect, evidence-backed false positive or explicit unresolved finding |
| Production signal regresses | Follow existing authorized recovery and incident process | Service restored and follow-up captured; no silent policy rewrite |
| Reports conflict, timeout or omit a required result | Retain all relevant records, mark the unresolved condition and use actual correction/exception policy | No favorable-report selection or timeout-as-pass; optional-check policy remains explicit |
| Test automatically “heals” | Retain original failure and verify unchanged target/assertion semantics; route behavior changes to actual owner | Cosmetic repair passes intended behavior and fails a real regression |

## Optional modules

**Optimization search:** only when the objective is measurable and constraints/oracles are credible. Separate search workloads from held-out checks. Count all search attempts and integration/review cost. P01 does not justify swarms for ambiguous product design.

**Multi-agent execution:** when authorized and a decomposition has a plausible benefit. Define ownership, shared state, input/output contracts, conflict resolution and the combined verification subject. Compare with a single worker at comparable budget; include coordination time and failures. Different personas are not independent assurance.

**Graph retrieval/architecture models:** add for relationship queries that ordinary search cannot answer reliably. Track provenance, update/invalidation and incomplete edges. Test both retrieval correctness and total effort. P15/P16 motivate hypotheses, not mandatory infrastructure.

For generated artifact boundaries or structural repair plans use [planning-evidence.md](planning-evidence.md). R12's scope roles are advisory and can be incomplete; R13's graph checks test realization of a proposed delta. Keep relevant behavioral acceptance independent, disclose omitted semantics and compare total cost before adding such machinery. Neither paper establishes enforcement or a universal stopping rule.

Use only the architecture views needed for the task. State canonical context, allowed operation and preserved invariants separately; diagrams omit some intent and nonfunctional requirements (P16). Repair stale/conflicting source facts before adding retrieval layers (P21). A syntax-valid schema, graph edge, AST or embedding score does not establish semantic correctness.

**Energy/carbon management:** record measurement boundary, hardware, estimation method and uncertainty. Compare matched quality and total work. P18 finds mixed RAG effects; do not equate token counts with energy or precise emissions. Defer optional work rather than weakening mandatory assurance.
