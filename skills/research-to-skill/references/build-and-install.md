# Build, validate, package, install

## Synthesis

Use available skill-authoring guidance when relevant, but keep the generated package usable without local private paths or unavailable companion skills. Inspect existing files and callers before removing resources in an update.

The folder and frontmatter `name` must agree. Use a descriptive lowercase hyphenated name. The `description` identifies the capability and intended requests; do not make an ordinary question trigger research and skill creation unexpectedly.

Put common operational decisions in `SKILL.md`. Put evidence in `references/evidence.md`, and specialized mechanics in focused references linked with loading conditions. A separate rule map is useful when the mapping would obscure the research ledger; do not duplicate it. Include templates only when they reduce repeated work. Do not mandate a script, fixed file count, README, changelog, or state machine without a purpose.

Every material rule needs a rationale: evidence, interface requirement, user constraint, or labeled engineering choice. Check the inference as well as the citation: does the support justify this action, for these tasks, with this strength of obligation? Preserve relevant exceptions in the operational wording. More specific instructions are justified for fragile operations, while open-ended tasks retain useful discretion.

For consequential rules, make the decision followable: what observable condition triggers it, what evidence is available to choose an action, what should the agent do, and what outcome or failure should it recognize? If evidence is insufficient, state a useful fallback rather than inventing certainty. This is a synthesis check, not a mandatory schema for every sentence; add an example only when it resolves a real ambiguity.

Review the generated skill from its eventual user's task. Keep research, packaging, and installation procedures in the authoring workflow unless they are part of the generated skill's actual purpose. Do not substitute arbitrary word/line limits for checking omitted requirements, ambiguity, contradiction, repetition, and actual behavior.

## Source reuse and license notices

For each material source, record its author or copyright holder if known, source URL and inspected revision, applicable license and exact license text or notice, and intended use: evidence or ideas only; quotation; copied or adapted expressive text, code, templates, or assets; or a dependency. Distinguish the generated skill's own license from those of incorporated material. A citation documents provenance; it does not itself grant reuse rights. A linked or independently installed dependency is not automatically redistributed. Use the actual source and its applicable license, not a catalog's license label alone; resolve conflicting, absent, or unclear terms before copying or distributing affected material.

When a source is reused as expression, check the exact license and any applicable file-level terms, existing notices, modification requirements, and compatibility with the intended package and distribution. Preserve the required copyright, license, attribution, modification and NOTICE information wherever the governing terms require it. MIT, for example, requires its copyright and permission notices in copies or substantial portions; Apache-2.0 has distinct license, change, and conditional NOTICE obligations. A bibliography or a link alone may not satisfy these requirements. Do not assume that a license for code covers third-party examples, datasets, or images in the same repository.

If the source informs only ideas or factual claims and no expressive content is incorporated, cite the source and describe the influence without asserting that copying occurred or automatically adding the entire license. Whether close adaptation constitutes protected expression can be uncertain and jurisdiction-dependent: flag the uncertainty, preserve a conservative attribution and applicable notices where feasible, and avoid declaring the result legally independent or compliant. A fixed word-count or similarity threshold cannot settle that question.

If rights or compatibility remain unresolved, do not copy, distribute, or install the affected material as cleared. Continue independent work: omit or replace the material where appropriate, document the blocker and assumptions, and seek rights clarification or qualified legal review if needed. Do not invent a license, copyright owner, permission, or universally required notice filename. Record the reuse assessment and choices alongside the evidence; distinguish citations for research from notices required for redistributed material.

## Validation

Check metadata, relative file links, dependencies, placeholders, and conditional reference loading. Use the target agent's existing skill validator if available; otherwise inspect these directly. Format checks are not a behavioral quality score.

Run any new helper on representative valid and invalid inputs. Verify meaningful effects, failure messages, and absence of unintended changes. Do not count a syntax check or `--help` as proof that the main operation works.

Before behavioral trials, write requests, raw inputs, and outcome-based grading criteria. Include a representative task, a failure or contradiction, and a scope/authorization boundary when relevant. Accept valid alternate solutions. Keep hidden rubrics and expected answers out of a fresh test worker's context. Use an independent agent when it adds meaningful confidence and delegation is available and authorized; otherwise accurately label the author review.

When an LLM grader materially determines a trial's conclusion, treat its score as an observation, not ground truth. Where feasible, compare a representative set of judgments with verifiable outcomes or independently established reference judgments; inspect the failure modes that matter for the task, such as order sensitivity, repeatability, and rubric-format effects. Report the grader, comparison basis, and unresolved limits. Scale this check to the consequence of the claim; do not infer validity from a stable score or raw agreement alone, and do not require human adjudication where suitable objective checks suffice.

When a trial tests synthesis, check whether the worker can retrieve the reference answer through its tools or workspace. Keep the underlying evidence available and exclude answer-bearing copies, or use a fresh synthetic case. If exposure cannot be ruled out, record that limitation before crediting the result as evidence of synthesis. For a lookup task, retrieving the requested answer may be the intended behavior.

Choose validation proportional to the uncertainty. Routine edits need focused checks of changed behavior and preserved constraints; their size alone does not require comparative experiments. An uncertain routing or decision rule warrants a realistic execution trial when feasible. Performance or improvement claims require matched baseline/revised trials. For example, a source reporting possible retrieval overhead can justify checking whether deferred guidance is found; it does not justify requiring a full benchmark after every documentation edit.

Inspect produced artifacts and action records, not just the worker's claim of success. A walkthrough with the expected answer already visible is design review, not an execution trial. Where execution cannot be run, record why and which consequential decisions remain untested. Name the validation actually achieved; neither a working archive nor a plausible walkthrough establishes followability.

If a trial is meant to exercise normal skill discovery and the task fails, check whether the skill was available, whether the relevant instructions were read, and whether the resulting action or artifact met the task requirements. Use the trace to choose the next check: investigate discovery when the relevant instructions were not read, or compare the guidance, actions, and output when they were. If the record cannot establish exposure, leave it unknown. A file read establishes exposure only. A forced-read rerun can help diagnose the problem, but report it separately from normal discovery.

Isolate tests from live accounts and installed skill directories unless those actions are explicitly within scope. Record the skill revision, model/environment if known, inputs, outputs, checks, and failures. If claiming improvement, compare baseline and revised skill on matched tasks, with repeated trials appropriate to variation. A single success is not a reliability estimate. Distinguish quality of generated instructions from success of tasks executed using them.

When measured skill gains drive optimization, retirement, or selective loading, separate the data used to choose a change from the data used to assess it. Where feasible, evaluate on held-out tasks or runs and compare a gain-based policy with a shuffled-label or other suitable null baseline. Group related variants from one task in the same split. Audit the task prompt, skill package, tools, runtime changes, and grader contract: a score can rise through benchmark-specific shortcuts or undeclared scoring rules without improving the intended behavior. Do not retire or gate a skill from a few negative cells; report uncertainty and resource costs. This safeguard applies to score-driven decisions, not routine focused checks after edits.

## Package

Validate required resources and links in the actual delivered layout. When a ZIP is requested or is the agreed delivery format, create it with one top-level skill folder and all its referenced resources. Keep an existing delivered archive consistent with authorized revisions. The following archive checks apply only when delivering an archive: Exclude caches, credentials, test scratch, and unrelated files. Inspect archive entries and extract to a temporary location; verify links and rerun required executable checks from that location. A package is not self-contained if it needs the author's workspace files. Report checks that were omitted and why.

Inspect the actual folder, generated plugin or marketplace, archive, and installed copy when applicable: each independently distributed form must carry the notices its included material requires, not merely a notice in an omitted source repository. Check generated copies against their sources and report unresolved licensing or notice gaps. A passed file check establishes presence, not legal compliance.

## Install in the target agent when requested

Identify the target agent, client version, project or user scope, and supported installation method from its current documentation or available local installer guidance. Respect the user-selected destination. Do not assume Claude Code, Codex, and GitHub Copilot share directories or plugin commands. Prefer the requested supported installer; use a direct folder copy only where supported. Preserve normal discovery unless explicit-only invocation was requested.

1. Resolve the actual destination and inspect whether a skill of the same name already exists. If it is the requested update target, review the difference and retain a recoverable backup outside the discoverable skill tree. If unrelated, choose a distinct descriptive name or clarify when intent is ambiguous.
2. Stage the complete validated folder. For an existing installation, avoid deleting it before the replacement is ready. Do not follow unexpected destination symlinks or merge stale files into a new package blindly.
3. Copy/publish only the intended skill. Use the host's authorized filesystem tools and permission mechanism. The user's install request is authorization; an operating-system or sandbox restriction may still need the tool's approval flow. Do not change global permissions or unrelated configuration to bypass it.
4. Compare file inventory and hashes with the validated package, recheck metadata and links, and report the actual installed location. Keep the packaged and installed versions consistent.
5. Report the host's documented reload or restart requirement, if any. Do not claim that loading or successful use was observed merely because copying succeeded. If discovery fails, inspect the host's current guidance rather than repeatedly reinstalling.

Installing a skill does not authorize downstream external actions, automatic updates, or schedules. If installation is blocked, deliver the finished package and explain the concrete blocker; do not describe the task as fully installed.
