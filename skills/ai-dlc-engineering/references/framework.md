# A small core with conditional extensions

The optimization target is useful, accepted delivery with acceptable defects, cost and human effort. “Best” requires a workload, constraints and measured alternatives. This architecture is a synthesis, not a consensus standard or a tested superiority result. Rule rationale and counterweights are in [decisions.md](decisions.md).

```mermaid
flowchart LR
    I[Intent and acceptance] --> R[Consequence and oracle]
    R --> W[Bounded work]
    W --> V[Verification]
    V --> D[Authorized delivery]
    D --> O[Operational feedback]
    V -->|defect or uncertainty| W
    V -->|wrong or incomplete intent| I
    O --> I
    S[Versioned decisions, context, evidence and findings] --- W
    S --- V
    S --- D
```

## Lifecycle contracts

| Decision point | Minimum useful input/output | Exit signal | Recovery |
|---|---|---|---|
| Frame | Problem, beneficiary, existing behavior, measurable success and unknowns | Owner can distinguish wanted behavior from a plausible alternative | Resolve material ambiguity; use a reversible spike if authorized |
| Route | Impact, reversibility, sensitive boundaries, oracle strength, actual authority | Work can be assigned with sufficient checks and capabilities | Narrow scope or add missing oracle/context |
| Prepare | Task-relevant context, design constraint only where needed, budget and stop rules | Agent can find the governing contract and execute a meaningful check | Repair environment or contract; do not add speculative process |
| Implement | Bounded assignment and durable decisions/findings | Inspectable candidate plus implementation evidence | Hypothesis-driven correction; stop/escalate on budget, unsafe boundary or nonprogress |
| Verify | Candidate identity, required checks, suitable environment, known limitations | Required checks give applicable results; unresolved blockers retained | Distinguish defect, flaky environment, faulty oracle and missing evidence |
| Review/promotion | Evidence packet, residual risk, existing owner/permission | Actual authority accepts this candidate under relevant policy | Hold, revise or record an authorized exception |
| Operate/learn | Released artifact, service signals, recovery path and owner | Outcome observable over the chosen window | Roll back/fallback or open a new bounded task; review policy revisions |

A developer working on a typo can carry these decisions in one short ticket and ordinary review. A payment migration may need separate records and rehearsal. Number of documents is not an outcome metric.

## Route by consequence before file type

| Observed condition | Proportionate path | Important counterexample |
|---|---|---|
| Local reversible change; clear intent and established check | Short loop, affected checks and existing review | A Markdown file changing agent permissions is a security boundary |
| New behavior or ambiguous acceptance | Clarify examples and negative cases; design only unresolved interfaces/invariants | Do not impose full design-up-front on a localized bug fix (P09) |
| Authentication, secrets, permissions, data loss, public contract or irreversible action | Relevant owner and independent assurance; staged rollout/recovery evidence where applicable | A configuration-only diff may have severe consequences |
| Cross-repository dependency or shared service | Explicit dependency/ownership map and integration order | Static dependency graphs miss reflection, dynamic consumers and operational coupling |
| ML/LLM product behavior | Pin code, data, transformations, model, prompt/retrieval and environment; dataset quality, slice evaluation, drift and fallback | Agent-assisted development of deterministic software does not automatically need this extension |
| Measurable performance optimization | Correctness constraints, representative workloads, held-out validation and budgeted search | Optimizing a benchmark can regress production behavior; P01 is strongest for narrow measurable tasks |

No universal numeric risk/confidence threshold is justified. Evaluate hard constraints and security/criticality overrides before file-type shortcuts or soft ranking. Missing material evidence yields an explicit unknown, with consequence determined by actual policy. “Fail closed” is appropriate for a required protected action with missing authority; it is not a reason to stop all harmless discovery. If no option meets a mandatory constraint, report no eligible option. A high score or model confidence cannot supply the missing eligibility.

## Component boundaries

1. **Intent and decision records:** source-linked requirements, assumptions and accepted choices; proportional to task complexity.
2. **Execution boundary:** worker harness, isolated workspace and tool broker where needed. Record workflow/skill/template and model/harness/tool/context versions; capability control lives below prompts. Inferred requirements remain proposals until material scope decisions are resolved.
3. **Evidence production:** tests, scanners, simulations, reviews and observations produce claims plus provenance. Candidate identity and configuration are necessary; identity alone does not make a claim true.
4. **Decision mechanism:** existing CI/SCM/release policy checks applicability, mandatory evidence and authority. Scale into a dedicated control plane only when existing mechanisms cannot reliably do this.
5. **Feedback:** technical outcomes, human effort, review capacity, cost and incidents inform a reviewed next revision. Automated updates must not silently change the governing criteria or permissions.

Storage can begin with versioned repository records plus existing CI and issue tracking. A graph database, blockchain, event service, vector store or custom DSL is optional. Select one only when a concrete requirement and comparison justify its operational cost.

## Verification and independence

Independent evidence means a different failure-detection basis: preserved tests from existing behavior, held-out acceptance, independently specified invariants, static analysis, domain review or production observations. Different agent names or providers can still share assumptions. Conversely, deterministic checks can share incorrect specifications. Explain the independence claim rather than asserting it.

Preserve the check's intent separately from the implementation. A test changing from “reject unauthorized access” to “request succeeds” requires an actual behavior decision. Locator repair can be harmless only if the assertion and user-visible behavior remain unchanged. Coverage helps locate exercised code; it does not show that assertions catch the intended faults.

For safety-critical systems, simulation and generation-loop success remain scoped evidence. Formal guarantees depend on specification, model, environment and proof assumptions; the presence of a formalism in a paper title does not supply those guarantees.

Validate gate behavior with the decision cases in [assurance.md](assurance.md). Known failure, missing evidence and conflicting reports need distinct dispositions. On restart, refresh affected validation and check whether existing authority still covers the action; request a new decision only when scope, expiry or actual policy requires it. Track availability and adjudication cost as well as false passes. Do not copy published gate pseudocode or reversed score formulas without review and executable checks.

For products making decisions about people, add stakeholder participation, affected populations, contextual fairness/error criteria, privacy constraints, appeal/escalation, and monitored tradeoffs. Do not assume one fairness metric or removing a sensitive attribute resolves the problem. Regulatory obligations require current authoritative interpretation for the actual use case; this toolkit supplies no legal determination.
