# Assurance decisions and recovery

Use this module when implementing a consequential evidence or promotion gate. These are engineering checks derived from P02/P03/P06/P09/P15, not validated production algorithms supplied by those papers. Reuse existing CI/SCM controls where they meet the contract.

For proofs, generated formal specifications or model-based assurance, also load [formal-assurance.md](formal-assurance.md): contract integrity, proof escapes, actual proof subject, useful auxiliary specifications and dependent repair need separate checks (R01–R03).

For a scorer reading mutable state, use [oracle-integrity.md](oracle-integrity.md): test state/action-log preservation, scoring order and exception handling alongside known-answer controls. Treat destroyed detector preconditions as coverage gaps. A right return value alone does not validate later readers of that state (R04).

## Define the decision before scoring

Identify the protected action, candidate, current configuration/policy, required evidence, accepted issuers and actual decision authority. Keep an observed check result separate from whether that result is applicable and sufficient for this action. A valid signature authenticates a claim under key/issuer assumptions; it does not establish the claim's truth, completeness or oracle quality.

Check consequential constraints before file-type, low-risk or confidence shortcuts. A missing required permission cannot be offset by a high aggregate score. A known required failure cannot be hidden by another successful report, averaging, or selecting a favorable attestation. Model confidence is an output to calibrate against labelled outcomes; it is not a probability of safety by declaration.

P03 Algorithm3 p14 inverts its failure branch (`failLayers = ∅` blocks), and its report-selection/status rules conflict across sections. P15 routes both configuration and score shortcuts before safety overrides. P16 Eq7 reverses the intended preservation metric. These concrete defects make source pseudocode and score formulas inputs for review and testing, rather than ready-to-run controls.

## Minimum decision cases

The disposition below applies to a protected action with required evidence/authority. Unknown does not prohibit harmless authorized discovery or repair. Optional evidence must have an explicit policy consequence; absence of an optional check must not silently become a new blocker.

| Input | Expected disposition and retained evidence |
|---|---|
| All required applicable checks pass; current authority permits action | Eligible for that action under the actual policy; not proof that every defect was detected |
| One required check fails; other checks pass; aggregate score is high | Hold; retain the failed branch and its finding |
| A required check did not run, timed out or cannot be interpreted | Inconclusive; required assurance remains unresolved; apply declared timeout/recovery policy |
| Passing and failing reports for the same required condition conflict | Preserve both; reconcile applicability/oracle error through a named decision path; do not select the favorable one |
| Report has wrong candidate, stale policy/configuration, invalid identity/signature or malformed required field | Reject that report as evidence for this action; record why; recompute with applicable evidence |
| Work resumes after candidate/context/policy changed | Restore decisions/findings and refresh affected validation; verify existing authority still covers the action. Obtain a new decision only when scope, expiry or actual policy requires it |
| Prior approval/token is expired, replayed or scoped to a different action | Reject its use as authority; retain work artifacts as inert data |
| Security/criticality override applies to a manifest-only or low-score change | Apply the override before any automated route |
| No candidate satisfies a verified mandatory constraint | Report no eligible option and remediation choices; do not promote the highest disqualified score |
| Optional evidence missing while required evidence passes | Apply the declared optional policy; disclose the gap without inventing extra permission requirements |

For an actual implementation, execute these cases against the real CI/SCM boundary, including threshold edges, malformed schema, concurrency/change between check and action, duplicate/conflicting records, key/issuer failure and restart. Test that prohibited actions are rejected, not merely that a log says “denied.” This package contains a rubric; it does not implement that boundary.

## Independent expectations and executable evidence

For a consequential check whose oracle may inherit the builder's assumptions, consider specification-first test design from the approved contract and public interface in a context without the implementation, tests or builder rationale. Record that information boundary and freeze those expectations before adding implementation-aware probes. Separate verification findings from repair proposals when independence is claimed; once evidence has been exposed to the builder, record that exposure and reassess which later claim remains independent. This is a conditional design option, not a compulsory new agent or second provider.

R10 found improved seeded-fault detection in a fresh same-model context, while another provider did worse in the tested pair. All builder releases were correct; the study measured incomplete test evidence, not fewer naturally occurring bad releases. Three small services and confounded model/capability/cost comparisons do not establish universal independence or staffing requirements. Its Verification Contract/report architecture was proposed, not evaluated with human release decision makers. Preserve existing authorization and apply evidence strength according to actual consequence.

When agreement supports a consequential acceptance claim, identify what the checks share that could hide a material error: for example a fixture, schema, calculation engine, configuration or data source. Use a proportionate known-answer case, controlled variation or check that avoids the shared dependency when practical. Record the supported claim and conditions for each affected output. If evidence still cannot discriminate, leave that part of assurance unresolved under the existing policy. Before treating disagreement as a code defect, compare the definitions and conditions each check actually used.

[R16](papers/R16.md) observed agreement between separate implementations at two coarse settings while their results moved substantially between settings. Changing the shared input exposed a limitation that adding a separate implementation had not covered. The same study found both passes and failures in different outputs of one configuration. D36 and A37 use this result to scope evidence. They do not import scientific tolerances or require dual implementation for routine tasks.

Validate the execution path as well as the assertions. Exercise relevant test discovery, parametrization, fixtures, setup/teardown and exception reporting with known passing and seeded failing cases. A collection/invocation error is not an observed product violation; retain the diagnostic and mark that assurance inconclusive. Required unresolved evidence follows the actual hold/recovery policy. Neither silently dropping the test nor counting its TypeError as a detected product defect is valid.

Check disputed expectations against the approved specification, including known-valid alternative implementations where available. Passing one reference implementation is necessary for some oracle checks but insufficient to show every assertion is required: a reference may choose one of several permitted behaviors. Preserve the disagreement, distinguish an open requirement from a demonstrable violation, and route a consequential ambiguity through the existing decision authority. Do not weaken an established requirement just because a builder disputes it. R10's reference filter still falsely blocked two valid programs on unspecified password behavior, and its broken parametrized-test runner inflated raw holds. A27/A28 cover these cases; [R10](papers/R10.md) retains original versus corrected metrics and limits.

## Availability and correction cost

Before making a new check blocking, evaluate it on labelled acceptable and unacceptable work, with held-out cases and relevant seeded faults. This applies to deterministic checks as well as probabilistic ones: reproducible verdicts can reproduce configuration errors. Shadow/advisory evaluation is an option when allowed by existing policy. It does not replace mandatory assurance already in force. P09's simulations show false-block tradeoffs and a single always-blocking validator stopping progress; its advisory coding benchmark does not establish a good production quorum. R07 supplies a concrete deterministic-gate counterexample with false holds and over-credited stopping.

Record true/false passes and blocks, inconclusive states, stalls, retries, overrides, adjudication waiting and active effort. Disclose how labels were established and disputed. Unknown ground truth stays unknown. Review repeated false holds and a compromised or unavailable blocker without silently weakening required controls. Specify who can correct the oracle, approve a legitimate exception and restore service, with evidence and audit.

When learned routing or the verifier changes, test retained and held-out cases before promoting the new revision; inspect severe false-safe cases separately from average accuracy. Pin policy, workflow/skill/template, model/provider route, harness, context, tools, verifier and environment. Different model names do not prove error independence.

## Scenario validity and halt attribution

Test the actual contract/configuration against representative payloads, including valid zero values, valid empty answers, required-versus-optional provenance and accepted field/item representations. A scenario-specific denial may correctly produce zero while a payable scenario does not. An absent required field remains a defect; do not accept every empty payload to repair a false hold. Check entity normalization and ordering only where order is semantically irrelevant. These are conditional probes, not a mandatory new schema.

Define state lifetime. Separate independent workflow/trial state from history that legitimately persists within the same workflow. Test whether a prior run's circuit breaker or validation depth silently changes a fresh run's verdict. Preserve the authorized policy and existing observations while repairing the binding or state-isolation defect; do not disable required checks to obtain progress.

For a claimed protective halt, retain the observed defect, applicable requirement, blocking finding and actual interception point. Distinguish a detected violation that was stopped, a warning while execution continued, a legitimate escalation, a false hold and unresolved attribution. A halt before the injected defect manifested does not demonstrate that defect's detection. A silent intended detector may be unexercised, pre-empted, observing self-corrected input or misconfigured; only an applicable exercised case supports a true-negative claim. Required policy can still justify a conservative stop under uncertainty, but that does not establish a measured true-positive catch.

Report protection and delivered output separately. Retain all attempted cases and false holds in the workload view; disclose any conditional subset without treating its result as the whole-workload benefit. Include correction/adjudication cost and work that stopped without delivery. Reduced model spend from stopping correct work is not demonstrated efficiency. R07's corrected selected-pair gains coexist with worse full-workload accounting in four domains, and its fixed engine was checked offline without a fresh live rerun. See [R07](papers/R07.md), cases A24/A25 and [pilot.md](pilot.md).

## Test repair and operational recovery

A locator repair is acceptable only within the authorized scope and with evidence that the assertion still checks the intended behavior against the intended target. Preserve the original failure. A changed assertion, business rule or expected result requires a behavior decision and applicable review. P30's healing boundary is a proposal; test it with cosmetic drift, a similar wrong target and a real regression before automating it.

For coupled AI products, rollback may require code, data transformations, model, prompt/retrieval, configuration and state together (P08). Small patches do not establish independent rollback units (P15). For consequential changes, an accountable maintainer should be able to explain failure modes and execute the recovery path; confidence or seniority alone does not establish this ability (P04/P07; current P12 revision R06). Use a bounded assessment when that ability is uncertain; [maintenance-evaluation.md](maintenance-evaluation.md) distinguishes system understanding from risk containment without claiming measured cognitive decay.

When deployed behavior contradicts passing checks, preserve its context and identify whether implementation, approved requirements, environment assumptions, evaluator or operational controls need repair. R03 supplies a conceptual diagnostic framework, not a measured benefit. Refresh affected checks and assumptions; routine bounded authority already granted remains applicable.
