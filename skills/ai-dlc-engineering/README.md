# AI-DLC Evidence Toolkit

A standalone research-informed skill and design toolkit, reviewed 2026-10-15. All37 selected version-pinned PDFs were read in full page text (561 pages, including embedded appendices and bibliography), with methods/results/limitations and visual checks recorded. Four additional original sources received targeted section checks. It does not establish a universally best framework.

The [full-reading audit](references/full-reading-audit.md) records complete page coverage, hashes, reader allocation and the residual P26 low-resolution fine-print limit. The [change record](references/full-reading-changes.md) shows what was added or corrected after the initial selective review. Detailed appraisals for each paper are linked from the ledger.

The [evidence additions](references/refresh-evidence.md), reviewed through2026-11-15, contain eleven fully read version records (307 pages): eight additional unique papers and three material revisions of reviewed papers. The historical37-paper snapshot remains unchanged. Use [oracle-integrity.md](references/oracle-integrity.md) for mutable-state scoring and executable/valid oracle checks, and [maintenance-evaluation.md](references/maintenance-evaluation.md) for dependent task sequences, follow-on changes and demonstrated understanding. Carry applicable earlier acceptance and unresolved failures across handoffs; distinguish inherited incorrectness from code-origin effects and final success from intervening regressions. Use [formal-assurance.md](references/formal-assurance.md) when relying on proofs or generating formal specifications. Consequential assurance may use contract-first context separation; neither another provider nor reference agreement guarantees correct independent expectations. Deterministic gates also need false-hold, configuration and halt-attribution checks; corrected scorers require refreshed comparisons. Current instructions remain a research-informed design aid; agent behavior and framework effectiveness have not been experimentally validated.

Start with [SKILL.md](SKILL.md) for agent use or [framework.md](references/framework.md) for the lifecycle design. Use [toolkit.md](references/toolkit.md) to choose concrete capabilities and recovery paths, and [assurance.md](references/assurance.md) when designing a consequential evidence gate. The [evidence ledger](references/evidence.md) records per-paper methods, findings, limitations, pinned versions and actual reading coverage; [corpus.csv](references/corpus.csv) records PDF hashes and metadata.

The [decision map](references/decisions.md) separates research-supported observations from conditional engineering choices. [pilot.md](references/pilot.md) defines a local comparison and documents the optional descriptive metrics helper.

Use the [work item](assets/work-item.md) and [review packet](assets/review-packet.md) when existing project artifacts are insufficient. Templates must be filled with real facts or explicit unknowns; they do not grant authority.

No installation is required to read/use these files. The optional helper and its execution checks require Python 3, standard library only:

```sh
python3 scripts/summarize_pilot.py evals/pilot-example.csv --hourly-rate 60
python3 evals/test_metrics.py
```

The sample is synthetic and the hourly rate is an accounting example. Read [validation.md](references/validation.md) for actual check results and remaining untested agent behavior/downstream effectiveness. Raw source PDFs and authoring scratch are outside this skill folder; required guidance is included here with public source links.
