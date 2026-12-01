# Integrity of stateful evaluation

Load when a benchmark, test harness or delivery gate reads mutable state to decide success. This is conditional engineering guidance from R04, not a requirement to build a benchmark platform for an ordinary code change. Reuse applicable existing checks.

## Establish the scoring contract

Identify the state being graded, the reference state, the caller that consumes the verdict, and any later reader. A correct return value does not establish that scoring left the environment intact. Reference execution should use isolated state, or reliably restore all graded state and action history on both success and exception paths. Preserve the original agent terminal state as evidence.

For the actual caller/oracle integration, select relevant checks:

- Scoring leaves the graded state unchanged; repeated scoring agrees in both verdict and retained state.
- Episode order does not change verdicts through shared caches or state.
- An injected scoring exception restores state and action history and propagates as the declared error. A swallowed exception or a destroyed probe precondition is an unresolved coverage problem, not a successful check.
- Session termination preserves the agent's final state and does not append hidden reference actions.
- Known unsuccessful actions, including a plausible reply without required writes, fail. A valid reference action sequence passes. Authorized output alternatives remain accepted.

State invariants and known-answer controls answer different questions; neither replaces the other. Verify that a fault actually reached the intended path before interpreting a silent detector. Distinguish detected, missed, inapplicable and unresolved variants; record the denominator and the tested implementations. An author-designed fault catalogue supplies no universal unknown-defect detection rate.

Runner validity and specification validity also require separate controls (R10). Invoke the intended test framework with its relevant parametrization/fixtures; argument-binding or collection failures leave product behavior untested. Keep those errors distinct from false expectations and real assertion failures. A known-good reference can expose some false oracles but may accept unspecified behavior that another valid implementation rejects. Use contract review and valid alternatives to investigate the dispute; do not treat reference agreement as complete intent evidence. See [assurance.md](assurance.md) and A27/A28.

R04 detected 54 of57 behaviorally separable variant–target combinations, with six additional combinations unresolved. Its exception-swallowing variant escaped on all three targets because the exception check became inapplicable. Two targets shared one benchmark's oracle implementation. The attempt to transfer to another framework failed; there is no independent-framework validation rate.

## Correct invalid measurements without losing provenance

If archived scores are suspect, retain original labels, corrected labels, cause, scoring revision, inputs and correspondence. Replay recorded tool actions against clean resettable state only when that reconstructs the relevant execution semantics. Check representative unaffected cases and recorded observations; disclose mismatches and missing data. Replay of actions is not regeneration of model decisions or independent experimental replication. If reference state cannot be reconstructed, report the limitation rather than fabricate a positive control.

Recompute affected baseline/candidate comparisons and selection decisions after correcting the scorer. Do not assume one uniform score offset or preserve an old ranking. Keep uncertainty on paired differences: a changed highest point estimate does not establish a unique winner. R08, the material v2 revision of R04, adds a nonuniform correction that changes the leading group while leaving its top two unresolved. Its other task/provider limits remain.

Identify what a check actually audits. Reviewing stored records for sufficient evidence does not test the scorer's state integrity; checking tool-interface conformance answers another question again. One passing audit cannot stand in for the required different assurance. These distinctions are engineering reasoning organized in R08; other studies summarized there were not independently appraised here.

R04's original benchmark runner consumed a correct return value and was unaffected. The authors' separate post-session scoring read state changed by the oracle, inflating their archived labels. Do not attribute those inflated labels to the upstream runner or unrelated published scores.

Pin policy text, tool descriptions, error vocabulary, locale and run period when relevant to the task. Compare configurations under comparable conditions and include trajectory failures as well as aggregate success. A changed input language may legitimately change behavior; a score difference alone does not demonstrate an oracle defect. R04/R08's language effect reversed across task domains, and component contrasts were exploratory and confounded with run period. It supports testing the actual configuration, not choosing a universally better language or importing a component ranking.

See [historical R04 appraisal](papers/R04.md), [current R08 revision](papers/R08.md), [assurance.md](assurance.md), [pilot.md](pilot.md) and cases A20/A21/A26.
