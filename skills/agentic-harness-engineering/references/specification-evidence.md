# Evidence assessment

Reviewed **2026-10-15**. Intended use: Codex designing, implementing, or auditing specification-governed agent harnesses. The review examines arXiv:2609.29921. This is a targeted review, not a systematic literature review or reproduction of a published system.

Focused follow-up **2026-10-17**: reopened the [source version history](https://arxiv.org/abs/2609.29921) and the Metrics paragraph/Table 1 in S1. The listed version remains v1; the recorded discrepancy is unchanged. Exact-name searches for SpecHarness replication and author code did not locate attributable new primary evidence. This limited check does not refresh the entire search coverage below and changes no operational rule.

Targeted maintenance screening **2026-10-18**: searched from the 2026-10-15 baseline with overlap to October 11 for revisions, provenance, bypasses, stale evidence and competing runtime checks. S1 remains v1 with its discrepancy unresolved. Rechecked AgentSpec version history and SQLite interfaces. S8, published October 14 and newly examined here, motivates a conditional recovery clarification; it is not a SpecHarness replication. Repository-specific issues and abstract-only leads did not establish transferable changes. This screening is not an exhaustive review.

Targeted maintenance screening **2026-11-15**: E09 motivates reconciling controller decisions with independently observed effects when validating a coverage or prevention claim. The inference does not require kernel monitoring or establish policy accuracy. S1 remains v1 and its metric discrepancy remains unresolved. Actual local checks and their limits are recorded in the validation file.

## Search coverage

All searches below were performed on the review date. Search snippets were discovery aids; claims below use inspected primary sources.

| Decision | Search and inspection | Outcome |
|---|---|---|
| What does the supplied work establish? | Supplied PDF, version history, HTML methods/results and Appendices A–E | Architecture and evaluation inspected; numerical inconsistency retained below |
| Is there a reproducible implementation or independent confirmation? | `"SpecHarness" "2609.29921" code repository replication`, `"SpecHarness" github Li Ma Wu`, `"SpecHarness" replication limitations failure`, exact-title limitations query | No attributable implementation or independent replication located in these searches; this does not establish absence |
| What can preventive mediation guarantee? | Followed the paper's Saltzer–Schroeder and AgentSpec references to originals | Broad architectural support; limited task-specific empirical transfer |
| Is declarative solving necessary? | SatLM original methods, results, limitations; author repository README | Conditional alternative; solver correctness remains relative to translated constraints |
| How can state updates be made atomic and current? | Official SQLite atomic-commit and isolation documentation | Storage guarantees are scoped to database transactions; external artifact consistency requires additional design |
| Does benchmark packaging affect reproduction? | SkillsBench author site and repository README | Registry versions and task formats need pinning; no benchmark execution performed |

Excluded from support: search aggregators, commentary blogs, unrelated repositories with AgentSpec-like names, and summaries that were not the original cited work. The AgentSpec v1 anonymous repository rendered no usable implementation through the available web reader. Its code was not audited. GuideBench's original study and other cited baselines were not independently appraised; their comparisons are treated as S1 author reports.

## S1 / E01 — Supplied study: promising bundled evidence, unresolved metrics

[Li et al., *Who Holds the Pen? Let Specifications, Not Agents, Sign Off*](https://arxiv.org/html/2609.29921v1), v1, **2026-09-24**; [PDF](https://arxiv.org/pdf/2609.29921v1). Inspected: architecture, methods, Tables 1–23, Appendices A–E.

Type: architecture proposal and paired benchmark study. Seven task-agent models run 87 SkillsBench and 1,042 GuideBench tasks. The compiler is selected on 14 development tasks, then frozen; official evaluators are held out. Table 1 reports macro pass 61.1%→73.1%; Table 16 gives a task-bootstrap gain interval [+9.1,+14.9] percentage points. Table 22 reports 1.53× task-agent tokens and 1.24× execution time, excluding preprocessing. These compare a bundle including validation, feedback, and repair, not commitment alone.

Internal discrepancy: the Metrics paragraph says Raw S–A equals 1−Pass. Table 1 gives Kimi Pass=60.9%, S–A=32.2%; the formula yields 39.1%. Several other rows also disagree. This is an unresolved author-text/table inconsistency, not a corrected result.

Only 44% of hard obligations receive closure-audited mediation. Extraction coverage is not semantic completeness. No independent reproduction was located. Treat numerical effectiveness as provisional; the architecture motivates local engineering tests, not promised gains.

## S2 / E02 — Reference-monitor design supports bounded mediation

[Saltzer and Schroeder, *The Protection of Information in Computer Systems*, §I.A.3](https://web.mit.edu/Saltzer/www/publications/protection/Basic.html), **1975**, accessed 2026-10-15. Inspected: design principles, especially complete mediation, authorization changes, and least privilege.

Type: foundational architectural guidance, not an LLM experiment. Checking every relevant access and revisiting cached authorization after changes supports auditing actual effect paths. The authors describe principles as design warnings rather than absolute rules. Transfer confidence is strong for the boundary distinction, but the source does not certify any modern sandbox. Skill implication: identify reachable alternate paths and scope prevention claims to the controlled boundary. Local bypass tests must establish what the implementation actually covers.

## S3 / E03 — Generated enforcement rules can omit relevant conditions

[Wang, Poskitt, and Sun, *AgentSpec*, v1](https://arxiv.org/html/2503.18666v1), **2025-03-24**, accessed 2026-10-15. Inspected: rule model, integration description, evaluation, threats to validity. [Author-hosted later paper](https://cposkitt.github.io/files/publications/agentspec_llm_enforcement_icse26.pdf) was discovered but is not the version appraised here.

Type: DSL, integration, and domain-specific experiments. Event/predicate/enforcement rules show a simpler action-control alternative. LLM-generated embodied-agent rules report 95.56% precision and 70.96% recall; strong rule precision does not imply complete extraction. Manual rule development and author involvement limit generalization. The v1 anonymous code link was inaccessible as useful source content. Skill implication: check source coverage and qualify predicates, rather than treat plausible generated rules as a complete specification. Do not import the paper's example human-approval policies into unrelated tasks.

## S4 / E04 — A solver is an option, with a translation boundary

[Ye et al., *SatLM*, v3](https://arxiv.org/html/2305.09656v3), **2023-10-11**, accessed 2026-10-15. Inspected: §§2–4, §6 limitations, model configuration; [author repository README](https://github.com/xiye17/SAT-LM), unpinned discovery snapshot, not executed.

Type: declarative parsing plus symbolic solving, evaluated mainly with code-davinci-002 on several reasoning datasets. The guarantee is relative to parsed formulas. Table 1 shows a slight greedy-decoding disadvantage to imperative program prompting on GSM; limitations include theory expressiveness and solver cost. These older reasoning tasks are not agent harnesses. Skill implication: use a solver when constraints and workload fit; inspect translation and omissions. Do not require a solver for simple artifact checks or claim formal correctness of natural-language requirements.

## S5 / E05 — Atomic records have a specific storage scope

[SQLite, *Atomic Commit*](https://www.sqlite.org/atomiccommit.html), live official documentation, accessed 2026-10-15; publication date not established. Inspected: §§1–3, rollback-mode scope, hardware assumptions, failure categories.

Type: authoritative implementation documentation. A transaction atomically updates its database records under stated storage assumptions. It does not describe a transaction covering arbitrary application files or remote services. The skill's recommendation to persist acceptance facts and an audit event together is an engineering application of this interface contract. For other stores, inspect their own guarantees; SQLite is an example, not a required dependency. Crash behavior of a particular implementation still needs testing.

## S6 / E06 — A consistent snapshot may be old

[SQLite, *Isolation*](https://www.sqlite.org/isolation.html), page last updated **2022-04-18**, accessed 2026-10-15. Inspected: connection isolation, snapshot behavior, write serialization, same-connection caveats.

Type: authoritative interface behavior. WAL readers can continue seeing an earlier snapshot after another connection commits. Database consistency therefore does not establish freshness of an external candidate or live resource. The skill's immutable candidate and version-comparison choices are engineering inferences; other mechanisms can meet the same requirement. Test the actual observation-to-release race rather than infer its absence from transaction use.

## S7 / E07 — Benchmark version is part of the experiment

[SkillsBench author site](https://www.skillsbench.ai/) and [repository README](https://github.com/benchflow-ai/skillsbench), live, accessed 2026-10-15. Inspected: registry/version label and native task-package quick start. The site identifies skillsbench@1.1 with 87 tasks; historical launch material describes a different snapshot. These are first-party packaging facts, not independent confirmation of S1's results. No implementation rule relies on the moving repository HEAD; reproduction would require pinning the actual dataset, evaluator, harness, model endpoints, and configuration first.

## S8 / E08 — Recovery semantics at an action gate

[Ferrando, *One Monitor Does Not Fit All*](https://arxiv.org/html/2610.19818v1), **2026-10-14**, accessed 2026-10-18; §§3.4, 5.1–5.3 and limitations inspected. [Supplement](https://arxiv.org/src/2610.19818v1/anc/validation/cross-boundary-results.json), commit `17e0c8cb5d7e04bf643fa23ac72f57cb1939dc3b`, inspected, not rerun.

Architecture plus controlled validation: serial LangGraph/Reelay and in-process MCP trials distinguish rejected requests from effects and permit scoped recovery. Erasing scope produces unsafe acceptance. The evidence uses constructed cases; four model witnesses are not a reliability study. Repository access failed. Transfer is a bounded engineering inference: preserve relevant history when recovery is allowed; explicit abort contracts remain valid. No general safety or performance gain follows.

## S9 / E09 — A decision record does not prove a prevented effect

[Toyoda, Leung and U, *guardscope*](https://arxiv.org/html/2611.15223v1), **2026-11-11**, accessed 2026-11-15; §§4.1–4.4, 5.2–5.3 and §6 inspected.

Type: coverage-measurement framework and deterministic replay experiments. Pi and OpenClaw fixtures reconcile control decisions with Tracee kernel observations; no LLM acts in the measurement loop. The workload exercises four of fifteen enumerated paths across eight topology designs. Other paths rest on design analysis. The study separates checked, bypassed, prevented and indeterminate outcomes; checked does not mean correct policy, and kernel observations have attribution, noise and semantic limits. No independent rerun or security-effectiveness result is claimed here. Engineering inference: correlate attempts, decisions and independent effect observations; qualify absence by observer coverage/health. Existing observers can suffice. Do not infer general prevention, require a kernel sensor, or adopt the study's path count as a complete inventory for another system.

## S10 / E10 — Command checking and dispatch must share an interpretation

[Li, *ParseGap*](https://arxiv.org/html/2611.29546v1), **2026-11-22**, accessed 2026-11-29; §§4, 7 and 8 inspected.

Type: differential checker/execution study and a structured-dispatch design. Eight vendor checkers are compared with GNU Bash 5.2 effects in Linux containers; component, fixed-output, live-product and controlled ten-model trials have different denominators. Utility tests include benign refusals and non-read-only over-allows. ShellPlan dispatches a checked plan; executable behavior, environment and utility semantics still require explicit assumptions. Corpus construction, unmatched sandbox policies, replay failures and direct verification prompts limit transfer. Payloads are partly withheld during coordinated disclosure. No local vendor reproduction or product fix was verified here.

Engineering inference: when a harness authorizes command text, bind authorization to the executed interpretation, resolved program and relevant environment; test utility effects and legitimate syntax too. A structured representation is an option, not a universal shell replacement or a guarantee against arbitrary helper behavior. C8 exercises a synthetic audit of this distinction; it does not reproduce ParseGap or measure protection efficacy.

## Evidence to behavior

The concrete runtime contract is original engineering synthesis. The study's component names, models, budgets, and thresholds are not implementation requirements.

| Decision when condition is observed | Basis and type | Applicability, counterweight, fallback | Observable test |
|---|---|---|---|
| Work on harness design/build/audit; preserve downstream authorization | User scope; engineering choice | A design request does not authorize deploying its eventual system | Scope case C4 |
| Map requirements to source and retain uncovered mandatory conditions | E01/E03/E04; engineering inference | Automatic interpretation can omit meaning; unresolved conditions remain visible | C1/C3 compare inventory with source |
| Use a tested, controller-bound validator before its result can block or establish acceptance | E01/E03; engineering inference | Determinism alone does not establish predicate fidelity; keep unqualified judgments outside automated certification | C1/C2 malformed/error cases |
| Claim prevention only for mediated or denied effect routes | E02, E01; architectural inference | Staging can support acceptance checks only while relevant effects remain confined | C2 alternate-route trace |
| Validate provenance and exact subject, then invalidate changed dependencies | E02/E06; engineering inference | Digests do not authenticate issuers; consistent snapshots can be stale | C1 replay/input-change/race cases |
| Commit state with audit evidence; bind release to the accepted snapshot | E05/E06; interface-informed design | Database transactions do not include unrelated effects; use reconciliation where needed | C1 atomicity and release cases |
| Keep errors unresolved and repair within the authorized budget | E01; engineering choice | Failed measurements and failed providers need different repair targets | C1 provider-unavailable case |
| Recoverable action gate: distinguish attempts from effects and retain necessary scoped history | E08; conditional engineering inference | Explicit abort policies remain terminal | C6 |
| Validate a coverage/prevention claim against independently observed effects | E09; engineering inference | Denial logs and absent events need correlation and observer-health evidence; inspection is not policy correctness | C7 |
| Authorize the command interpretation actually dispatched | E10; conditional engineering inference | Structured plans still need executable/environment binding and utility-effect checks; preserve legitimate syntax | C8 |
| Measure legitimate success, false acceptance, rejection, and total cost separately | E01/E03; methodological inference | Source metrics have unresolved issues; rejection alone can look deceptively good | C5 matched-trial rubric |

## Remaining uncertainty and refresh triggers

No full SpecHarness implementation, full benchmark rerun, production isolation test, or matched effectiveness comparison was performed. The reference protocol is not a validated production controller. Actual skill checks are recorded in [validation.md](../evals/validation.md).

Refresh this assessment when the authors clarify the Raw metric discrepancy, release attributable code or raw runs, independent replications appear, or a concrete target changes its dispatch, storage, or provider interfaces. A new model or domain warrants local evaluation. Recurring maintenance is configured separately from this portable package.
