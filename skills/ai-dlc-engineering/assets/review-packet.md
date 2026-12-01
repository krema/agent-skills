# Review packet template

This is a fillable handoff, not proof of completion or permission.

1. Work/specification revision and intended behavior:
2. Candidate commit/artifact and relevant configuration:
3. Actual changes and affected consumers:
4. Acceptance evidence: check, subject, observed result, provenance and limitations:
5. Preserved-behavior and negative-case evidence:
6. Independent detection basis; correlations or oracle gaps:
7. Security/privacy/migration/architecture concerns triggered by this change:
8. Open findings, proposed resolution, verified closure or authorized exceptions:
9. Human explanation of consequential behavior, likely failure and recovery:
10. Total effort/cost and remaining uncertainty:
11. Existing decision authority and its concrete disposition:
12. Rollout/monitoring/recovery evidence when delivery includes deployment:

Use pass, fail and inconclusive accurately. A check that did not run is not a pass. A different candidate or incompatible configuration needs a new applicable conclusion. Retain raw evidence in the existing evidence system rather than copying favorable summaries alone.

For blocking controls, disclose false holds/stalls, conflicting reports, timeout handling and correction cost where measured. Separate observed execution from an agent-generated plan. If work resumed, identify refreshed validation and whether existing authority still covers the action; obtain a new decision only when scope, expiry or actual policy requires it. If tests were repaired, retain the original failure and evidence that the target/assertion still express the governing behavior.

If a formal proof is used, record its actual subject, approved contract, trusted assumptions and verifier configuration; check unauthorized contract changes and proof escapes. Identify correspondence to the delivered artifact and separate surrogate results from implementation/integration evidence. Generated auxiliary specifications need adequacy checks and refreshed dependent proofs after repair. Use the conditional [formal-assurance guidance](../references/formal-assurance.md).
