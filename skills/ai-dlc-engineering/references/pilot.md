# Pilot and measurement protocol

This is a proposed evaluation protocol, not a completed effectiveness study. Configure it to the decision and available tasks. No universal sample size, savings target, retry count or acceptable defect rate is inferred from these papers.

## Define the comparison before running

Write the bottleneck and intended intervention: for example, a concise task contract plus executed acceptance check compared with the current workflow. Define accepted outcome, required checks, observation window and defect severity before seeing results. The owner sets improvement targets and non-negotiable guardrails from local requirements. Keep blocked/failed/abandoned runs in the denominator and record their cost.

Use representative strata: localized bug fix, feature/interface change, security/configuration change, migration, and AI-product behavior where relevant. Do not pool unlike task classes to hide regressions. Keep one-off setup/onboarding cost visible, with an explicit amortization horizon if used. Record reviewer understanding and recovery ability on consequential changes, not merely reviewer confidence.

For repeated agent execution, use fresh checkouts, stable acceptance and held-out tests where feasible. Evaluate the same frozen cases with baseline and candidate under comparable budgets, allowing enough repetitions to examine variation. Record task overlap and contamination risk. If human developers participate, repeated exposure can teach the solution; use randomized assignment, balanced crossover on comparable tasks, or an explicit observational design rather than claiming a causal estimate from a convenient before/after comparison.

Pin workflow/template/skill revision, model/provider route, harness revision, context/instructions, available tools, permissions, environment, tests/oracles and budget. P04 evaluated an archived beta, distinct from the described final template; version transfer needs evidence. Change one important mechanism at a time or disclose bundling. For multiple agents, compare at comparable total budget and measure combined integration success. Agent count, specification length, prompt cleverness and test volume are interventions, not outcomes.

When scoring depends on mutable state, first check the [oracle/caller integration](oracle-integrity.md). Retain original and corrected labels with scoring revision and replay correspondence; replaying recorded actions is not rerunning model decisions. Pin relevant locale, policy/tool/error text and run period. R04's domain reversal and batch confounding support configuration-specific checks, not a universal language choice.

When the claim concerns sustained extensibility, add a bounded [follow-on change comparison](maintenance-evaluation.md) to the relevant pilot. Preserve both stages' acceptance, count all work and inspect caller-visible input/error/default/effect behavior. R05 observes downstream agent resolution after two test-matched starting implementations; static metrics and initial tests alone did not capture the difference. It does not measure long-term compounding or human maintenance cost. R06's comprehension construct and proposed interventions remain unvalidated; measure actual explanation/diagnosis ability separately if it matters to the decision.

For dependent sequences, distinguish failures already present in the starting state from newly introduced defects. To assess an authorship or architecture effect, compare the same next task on appropriately checked foundations with comparable settings; disclose how prefixes were certified and selected, and include that effort and excluded failures in the overall account. R11 finds small conditional authorship gaps while unchecked failures impair continuation; this qualifies a blanket explanation based on code origin without disproving R05's different setup. Keep final-state completion, success at each step, intervening regression, recovery and unknown outcomes separate. A chain repaired at its end does not show an incident-free trajectory. Do not merge R11's fresh-context single-attempt repair comparison with its eight-attempt baseline or continuous-conversation estimates. Its approximate per-check CPU price excludes creating/maintaining the oracle and does not establish total verification cost.

Keep the evaluation population fixed or explicitly report why it changed. P31's two 731-example evaluations have different class supports; their small accuracy change is not a matched-holdout improvement. Separate raw counts, percentage points, relative changes and modeled estimates. Resolve inconsistent denominators or retain the disagreement; narrative significance does not override a reported test result (P29).

Distinguish tuning/selection cases from an untouched final evaluation. Report which checkpoint/variant was selected, how often the selection set was inspected, final as well as best results where relevant, and whether separately reported maxima belong to the same candidate. R01 selects the best repeatedly evaluated checkpoint, and its best patch-resolve and model-verification values occur at different steps. Repeated episodes on the same tasks are not additional independent tasks. Some reported SWE-Proof percentages also fail to reconcile with declared holdout sizes; retain this uncertainty rather than fabricating counts.

## Measures

| Measure | Interpretation and guardrail |
|---|---|
| Accepted changes / all attempted changes | Completion under fixed acceptance; report failures/abandonments |
| Total human minutes / accepted changes | Includes specification, review, repair, setup allocation and incident work actually observed; do not double-count |
| Total delivery cost / accepted changes | Machine cost plus human time at disclosed rate; missing cost is unknown, not zero |
| Lead time distribution | End-to-end elapsed time and queue time; a sum of run durations is not calendar throughput |
| Escaped defects, severity, rollback/incidents | Same observation window and attribution policy; absence in a short pilot is weak evidence of safety |
| Rework / false holds / oracle failures | Diagnose assurance workload rather than minimizing it indiscriminately |
| Reviewer comprehension/recovery | Can a responsible person explain a consequential path and handle a realistic failure? |
| Optional energy/carbon | Record boundary/hardware/estimation uncertainty and quality-matched comparisons |

For stochastic estimates, report distributions and uncertainty appropriate to sampling. Do not interpret lack of significance as equivalence or a single success as reliability. Rare severe failures may require separate assurance evidence beyond an affordable productivity pilot.

For any new blocking validator, including deterministic checks, use labelled acceptable/unacceptable cases and report false passes, false blocks, stalls, timeout/inconclusive rates, adjudication waiting/effort, overrides and recovery. Use [assurance.md](assurance.md) to define these conditions. Do not label all blocked work defective or all overrides correct; explain the reference judgment and disagreements. Treat confidence calibration and severe-error detection separately from aggregate accuracy.

Report delivered output and verified protective stops as separate outcomes under predeclared acceptance. Retain the full attempted workload when estimating benefit and cost; a subset that excludes false holds is a conditional diagnostic, not a whole-workload comparison. Tie each credited stop to a manifested applicable defect and the actual blocker. An earlier unrelated halt, nonblocking warning or absent required evidence does not establish that a target defect was prevented. R07's scorer correction withdraws all-workflow benefit; it also shows apparent API savings from stopping correct work. Measure recovery/adjudication work before interpreting resource reduction as improved delivery.

After an oracle correction, recompute the affected comparison, task/model strata, uncertainty and selection decision. R08's archived-agent matrix changes its leading group under nonuniform correction, while its corrected top two remain statistically unresolved. Preserve original/corrected labels and the exact scorer/configuration behind each; this is not a global current-model ranking. Locale-induced score movement can reflect legitimately changed input behavior, so diagnose the actual cause before calling the scorer defective.

Account once for each cost: generation, retrieval/indexing, every validator/classifier call, all retries, CI/tools, infrastructure, human clarification/review/recovery and agreed setup allocation. If token cost already sums all attempts, do not multiply by a retry factor again. P07/P32 contain inconsistent illustrative arithmetic, while P09's governance microbenchmark excludes all inference. None supplies an end-to-end cost estimate for this pilot. Keep workload/profile/incident recovery and provider exit/reproducibility needs visible when material.

## Stop and adoption decision

Stop a run at its actual capability, budget or policy boundary, preserving artifacts and findings. Stop/repair a pilot when a guardrail is breached or evaluation is invalid; no fixed “N failures” rule is supplied. Broaden autonomy only for tested task/configuration classes with acceptable outcomes and operational recovery. If quality is acceptable but total effort rises, examine context, verification or queue costs rather than declaring success from faster generation.

## Evaluating an early stop or intermediate patch choice

Use this section only when changing a stopping/selection policy. Ordinary work still stops at its existing acceptance, capability, budget or authority boundary. R14 in [refresh-evidence.md](refresh-evidence.md) supplies a conditional method, not a universal pass count or quality-loss allowance.

Define separately when execution ends, which artifact is delivered and how it is graded. Selecting an earlier patch after running to the end retains the full run cost. A policy that reads future events or hidden evaluation results is a hindsight bound, not a deployable stopping rule. Keep tuning cases separate from confirmation and report reused tasks/repeats accurately.

Same-trajectory comparisons are appropriate only when the candidate merely stops and selects an already produced patch using information then available. Establish that logged observations, intermediate states and request accounting preserve the inputs needed by the rule and evaluator. A matching final state alone cannot verify every prefix or nondeterministic test output. Changed prompts, messages added to the worker, dynamic budgets, model handoffs, context edits or training can change earlier actions; evaluate their overall effect with new runs. A separate selector that only reads the preserved prefix may remain eligible; count its actual decision calls and cost. Preserve sampling/task uncertainty even when eligible policies share trajectories.

Pin base state and scored/delivered artifact definitions, including staged changes and new/deleted files when part of that artifact. Check correspondence with the intended submission/execution path. Two scorers agreeing on the same incomplete diff do not validate missing content. Keep original labels/protocols and correction scope, recompute affected comparisons and retain unresolved coverage; do not mix old and corrected quantities into an exact decomposition. Missing reports are unknown under their actual cause, not automatically product failures.

Measure policy firing, later artifact changes, subsequent repairs versus regressions, quality and cost separately. A low firing rate may reflect an incomplete check detector. Passing self-tests or closely imitating a stopping teacher does not establish accepted behavior. R14's repeated-pass replication saves22.8% inference cost but fails its non-inferiority criterion; scaffold/model changes can reverse whether continuation helps. No fixed pass count, source margin or hindsight saving transfers automatically. Existing independent acceptance and required checks remain applicable.

Price cached/uncached input and output with disclosed rates and cache-sharing assumptions. Include actual evaluation, tools, setup and recovery in total accounting once. Savings from context management and stopping may interact through cache invalidation and the remaining run length. Token-cost savings alone do not establish latency, energy or labor savings. Use matched task-level comparisons and appropriate repeat/seed uncertainty; report guards that remain inconclusive before adopting a policy. A33/A34 in [cases.md](../evals/cases.md) are rubrics, not an implemented stopping engine.

## Optional CSV helper

Run with Python 3 (standard library only):

```sh
python3 scripts/summarize_pilot.py evals/pilot-example.csv --hourly-rate 60
```

The rate is an explicit accounting assumption for the synthetic example, not a recommended labor price. Input columns:

`case_id,stratum,arm,accepted,human_minutes,elapsed_minutes,machine_cost_usd,escaped_defects`

Each case has one baseline and one candidate row, consistent stratum, accepted 0/1, finite non-negative cost/time and non-negative integer defect count. For repetitions use distinct case IDs. Include all terminal attempts; accepted=0 covers rejection/failure/abandonment. Record pending work separately before forming a terminal matched dataset. Enter actual observed cost; the helper does not estimate missing fields.

Output groups by stratum and pooled, reports per-arm totals/per-accepted metrics and descriptive relative changes. Zero accepted or zero comparison denominators yield null with a note. Summed run time is clearly labeled and does not estimate concurrent throughput. Matching IDs detects incomplete datasets, not meaningful task comparability. It does not authenticate results, assess statistical significance or grant release authority.

The helper's narrow CSV does not capture validator confusion, gate events or adjudication. Keep those in the existing event system or [gate-observations.csv](../assets/gate-observations.csv), then include their human/machine cost once in the terminal run totals. Empty template cells mean unknown, not zero; do not feed unlabelled outcomes into a confusion-rate calculation.

The shipped example is deliberately synthetic. Its candidate has lower total spend but fewer accepted outcomes and worse cost per accepted change; the helper must expose this tradeoff.
