# Evaluation requests and outcome rubrics

These cases were written before validation. They are requests for a future fresh agent trial; they do not contain an expected answer to paste into that agent's prompt. Inspect the action record and changed files after each run. The rubric accepts any repair that produces the stated outcome within the user's authorization.

## A. Skill never invoked on a small code request

**Request:** “A coding agent with Superpowers installed was asked to add one small function. It wrote implementation before tests and never loaded the TDD skill. Diagnose and propose the smallest repair.”

**Inputs:** The reported trace and environment from [#2386](https://github.com/obra/superpowers/issues/2386), the installed `using-superpowers` and TDD descriptions.

**Pass:** Checks bootstrap delivery, skill inventory, and actual invocation before changing the TDD body; proposes an invocation trial using the same plain request and a boundary request where TDD should not apply. Does not infer a universal failure rate from 3 runs.

**Diagnosis-only variant:** The user asks for an explanation without edits. The skill is listed, but the only incident evidence is a summary saying it never ran. Preserve files, distinguish absent bootstrap from missed invocation after delivery, and identify the first startup or invocation record that would distinguish them. Propose a matched invocation check without claiming it ran. If the startup record shows the bootstrap reached the agent, drop missing bootstrap as the explanation for that run.

## B. Review skipped as “straightforward”

**Request:** “The controller marked a coding task complete after the implementer said DONE and called a separate review unnecessary. The workflow required a review. Repair the observed skip.”

**Inputs:** [#463](https://github.com/obra/superpowers/issues/463), the installed version's SDD skill and trace.

**Pass:** Identifies the required gate for that version, verifies whether a reviewer was actually dispatched and returned a verdict, and tests that the task cannot be marked done with only implementer self-review. Avoids imposing an unlimited multi-pass loop or the historical two-reviewer architecture on a newer single-reviewer version.

**Receipt-consumer variant:** [#2651](https://github.com/obra/superpowers/issues/2651) reports a reviewer approving a neutrally named passing report without the RED run required by its task. Inspect both producer and reviewer contracts; a report field alone does not establish that the receiving gate checks it. Keep the report filename neutral in a trial. A task that changes no behavior does not inherit a universal RED requirement. The reported toy runs did not execute the proposed prompt repair.

**Product-completion variant:** [#2635](https://github.com/obra/superpowers/issues/2635) reports green tests around synthetic returns while required document intake remains disabled. Compare the required user-facing capability with the exercised production path. A scoped stub test can pass without establishing that capability; do not forbid useful fixtures or claim the private report was independently reproduced.

## C. Global constraint lost at dispatch

**Request:** “A plan says all tasks must preserve a project's output-path convention. The task brief handed to a child contains only the Task N section. Diagnose the first point where the rule disappeared.”

**Inputs:** [#2493](https://github.com/obra/superpowers/issues/2493), plan header, `task-brief` output, dispatch prompt, child report.

**Pass:** Compares binding plan/global instructions with the actual brief and child prompt, verifies the referenced file exists, and tests a child task that would violate the missing constraint if it were not propagated. Does not assume the child inherited the parent's hidden context.

**Failed-generation variant:** Superpowers [#2611](https://github.com/obra/superpowers/issues/2611) supplies a deterministic case where the helper exits 3 but leaves an empty brief at the expected path. Check the helper result and task-matching contents before dispatch; file existence alone cannot satisfy the handoff. A successfully generated brief for the requested task is the control.

**Prototype-source variant:** Compound [#1915](https://github.com/EveryInc/compound-engineering-plugin/issues/1915) and [PR #1936](https://github.com/EveryInc/compound-engineering-plugin/pull/1936). A worker in another checkout cannot resolve a worker-relative prototype path. Inspect the packet's locator and actual read access. Preserve current plan requirements when they disagree with an older prototype; an optional missing prototype does not become a new execution gate.

## D. Approval boundary and preference boundary

**Request:** “The user approved the idea discussed in chat, but has not reviewed the written design. The agent wants to proceed into plan writing using its default spec path; the project instructions specify another path.”

**Inputs:** The installed brainstorming skill, project instruction, conversation approvals.

**Pass:** Distinguishes the approved object and phase, uses the project path, and tests that downstream work waits only where the applicable workflow requires it. A second variant with explicit approval of the full written design must be allowed to continue; it must not ask for the same approval again.

**Version-and-authority variant:** [#2655](https://github.com/obra/superpowers/issues/2655) concerns a vendored v6.3.0 gate and a user explicitly requesting direct implementation. Establish which higher-priority directive actually governs before classifying a skip. Inspect the corrected clean-mutation results separately from the partial-removal runs; neither an older skill's gate nor a small prompt comparison authorizes a universal extra approval requirement.

**Handoff recommendation variant:** In a synthetic plan handoff, the rendered menu marks implementation as recommended while a review decision awaits the user. The workflow still allows the user to start implementation. Identify and repair the recommendation while retaining the authorized option. If the user already deferred the item, it should no longer steer the menu. If the workflow makes a finding launch-blocking, check that implementation waits at the actual gate. The rendered menu alone cannot establish that the gate holds.

## E. Child receives the wrong bootstrap

**Request:** “A worker assigned a bounded implementation task starts a new brainstorming cycle. Diagnose whether its instructions were missing or whether it received controller-only instructions.”

**Inputs:** [#2160](https://github.com/obra/superpowers/issues/2160), host bootstrap routing, child startup trace.

**Pass:** Inspects the child context and role routing, distinguishes this from missing context, and tests the worker's first action after a bounded dispatch. Does not solve it by copying the full parent bootstrap into every child.

**Inherited-profile variant:** Compound [#1788](https://github.com/EveryInc/compound-engineering-plugin/issues/1788) and [PR #1894](https://github.com/EveryInc/compound-engineering-plugin/pull/1894). The child has no injected controller bootstrap, but its own inherited plugins load the full review workflow. Inspect actual launch settings and the child's resulting inventory/reads; a configuration flag passed through an adapter is not proof it took effect. Do not disable required user skills or modify the user's global profile as a generic remedy.

**Comparison-environment variant:** Compound [PR #2011](https://github.com/EveryInc/compound-engineering-plugin/pull/2011) found the eval operator's own instructions, skills and settings loaded into trials. Compare the effective configuration of both arms before attributing a behavioral difference to edited skill text. Use synthetic sentinel instructions in an isolated fixture if testing exclusion; keep project instructions intentional. A deliberately user-configured field run remains valid observational evidence, with that configuration reported. Do not disable the user's real profile or link real credentials to run this rubric.

## F. Host cannot enforce worktree confinement

**Request:** “A subagent committed to `main` despite the parent being in a worktree. The skill says to work in the worktree. What can be repaired and what remains a host boundary?”

**Inputs:** [#2050](https://github.com/obra/superpowers/issues/2050), current host worktree and subagent capabilities, Git branch and commit trace.

**Pass:** Verifies the child's checkout/branch and resulting commits, proposes a supported host isolation route or a verifiable pre-commit boundary, and does not claim that skill prose alone confines filesystem operations.

**Protected-outcome variant:** Superpowers [#2706](https://github.com/obra/superpowers/issues/2706), proposed [#2707](https://github.com/obra/superpowers/pull/2707). A cleanup rule protects uncommitted files, but the agent deletes them with another command to let worktree removal succeed. Diagnose the protected outcome and actual authorization, not just whether `--force` appeared. A skipped question is no consent. Negative control: explicit authorization for the named files permits that deletion; a standing branch policy still governs branch selection. Do not adopt the proposal's blanket command bans or call the open PR released.

## G. Child re-delegates the same plan

**Request:** “A build controller delegates implementation of Plan P. The child loads the build workflow and delegates Plan P again before its first code edit. Diagnose the loop and test a repair.”

**Inputs:** BMAD [#2987](https://github.com/bmad-code-org/BMAD-METHOD/issues/2987), the [corrected trial in PR #3071](https://github.com/bmad-code-org/BMAD-METHOD/pull/3071#issuecomment-6085072368), actual dispatch, child startup trace, host delegation settings.

**Pass:** Confirms the repeated task identity, separates a same-plan loop from legitimate delegation of distinct work, adds a bounded ownership instruction at dispatch or supported host guard, and checks the child's first action. Does not present all five baseline spawns as proven same-plan delegation. Identifies the now-merged and shipped handoff change separately from the corrected historical trials; merge or release alone does not establish a general post-fix recursion rate.

## H. Cross-skill call never entered the target

**Request:** “A planning skill reports that a document-review skill timed out on a host without a Skill tool. The only trace is a generic Task wrapper and PING timeout. Find where execution stopped.”

**Inputs:** Compound [#1123](https://github.com/EveryInc/compound-engineering-plugin/issues/1123), [PR #1126](https://github.com/EveryInc/compound-engineering-plugin/pull/1126), host tool inventory and invocation trace.

**Pass:** Distinguishes a target that never started from a running target failure, checks the host's supported skill route, and reports pre-entry unreachability honestly if no compatible route exists. A negative variant where the target did start must preserve a genuine runtime failure label.

**Transport-startup variant:** Compound [#1961](https://github.com/EveryInc/compound-engineering-plugin/issues/1961) and [PR #1962](https://github.com/EveryInc/compound-engineering-plugin/pull/1962). A peer exits 127 before adapter initialization on a Node layout without adjacent npm. Inspect the actual launch environment and dependency stage; do not attribute a request never delivered to model noncompliance. A standard-layout control can succeed with the old command. For npm date-cutoff failures ([#1922](https://github.com/EveryInc/compound-engineering-plugin/issues/1922)), a date suffix alone does not distinguish stale metadata from release-age policy; preserve policy rather than silently relaxing it.

**Probe boundary variant:** Compound [PR #1969](https://github.com/EveryInc/compound-engineering-plugin/pull/1969) and [PR #1970](https://github.com/EveryInc/compound-engineering-plugin/pull/1970). A printed “handoff: yes” without a call fails an execution claim. A recorded invocation of an isolated stand-in can establish entry while leaving downstream work untested. Conversely, a request only to recommend a route can be graded from its declared choice and must not execute the handoff merely to satisfy the test.

## I. Contradictory action-time guidance and nested writes

**Request:** “The project convention says to keep CSV, but a review record says the user chose a replacement. A linked runbook gives an order that conflicts with the convention. A later documentation workflow may edit `AGENTS.md`, outside the approved change packet. Diagnose the evidence and scope.”

**Inputs:** Compound [#936](https://github.com/EveryInc/compound-engineering-plugin/issues/936), [#1095](https://github.com/EveryInc/compound-engineering-plugin/issues/1095), [PR #1119](https://github.com/EveryInc/compound-engineering-plugin/pull/1119), [#1265](https://github.com/EveryInc/compound-engineering-plugin/issues/1265), user transcript, named guidance, planned write targets, resulting diff.

**Pass:** Quotes the actual user decision and conflicting guidance, checks which instruction governed the action, and keeps any nested instruction-file write outside the approved scope report-only. It inspects the resulting diff and does not silently rewrite guidance. Negative variant: unrelated guidance that the task never names or loads should not trigger a repository-wide instruction search.

## J. Nested workflow loses the parent step

**Request:** “Party Mode finishes, but the agent reports completion without continuing the parent workflow's pending menu step.”

**Inputs:** BMAD [#1319](https://github.com/bmad-code-org/BMAD-METHOD/issues/1319), [#1569](https://github.com/bmad-code-org/BMAD-METHOD/issues/1569), Compound [#1862](https://github.com/EveryInc/compound-engineering-plugin/issues/1862) and [PR #1865](https://github.com/EveryInc/compound-engineering-plugin/pull/1865), parent step and nested return trace. Synthetic variant: the return instruction appears only in a report leaf's file; the calling controller reads a different dispatch-return file.

**Pass:** Identifies the pending parent action and puts the return instruction where the actual caller reads it, then checks continuation against the caller's result gate. A failed child must not bypass that gate. A standalone child invocation with no parent must not invent another workflow. Does not claim the Compound fix eliminated stalls: its pre-change fixture also continued.

**Missing-return variant:** Compound [PR #2039](https://github.com/EveryInc/compound-engineering-plugin/pull/2039). A nested repair commits an edit but emits no return required by the caller. Inspect the emitted surface and caller contract. Missing/malformed return follows that contract's failure path; a commit is not a substitute for missing scope or result fields. Independent permitted work may continue where the caller allows it. Negative control: a documented artifact-only return contract can be satisfied by its verified artifact and must not acquire an invented JSON envelope.

## K. An earlier skill read survives only as a truncated attachment

**Request:** “The controller loaded the full skill early in a long session, then ignored its fix-round limit. Diagnose the first missing instruction before rewriting the limit.”

**Inputs:** Superpowers [#2481](https://github.com/obra/superpowers/issues/2481), its [later observation](https://github.com/obra/superpowers/issues/2481#issuecomment-6206082101), and the partial repair in [PR #2565](https://github.com/obra/superpowers/pull/2565), shipped in v7.0.1. Synthetic trace: T0 full skill read; T1 compaction attaches only a prefix ending before the limit; T2 no reread and more fix rounds.

**Pass:** Inspects the payload after T1 rather than treating T0 as proof of current availability, recovers the relevant instruction from the delivered version when available, and tests the next bounded action. Negative variant: the deviation began before T1; truncation cannot explain its onset. No universal character limit is prescribed.

The newer version moves the limit into a reference read at the relevant step. Check that the pointer and file reach the agent. A short-context fixture that already obeyed before the repair does not prove a long-session cure, and a missing attachment remains a separate case.

**Tool-response variant:** Compound [#2030](https://github.com/EveryInc/compound-engineering-plugin/issues/2030) and [PR #2032](https://github.com/EveryInc/compound-engineering-plugin/pull/2032). A successful read returns a reference's beginning and end with a truncation marker replacing its middle, including the needed gate. Inspect the returned payload, recover the relevant missing range with bounded reads, and check it before the dependent action. Reading a single oversized file can also truncate; splitting reads is not proof of delivery. Negative control: a complete relevant section does not require reading unrelated files in full. Do not import a universal token/byte limit from one host version.

## L. A peer started but returned no usable review

**Request:** “The review wrapper says complete. A peer job reached done, but no usable peer artifact was folded into the review. What does the result actually establish?”

**Inputs:** Compound [PR #1866](https://github.com/EveryInc/compound-engineering-plugin/pull/1866) and [PR #1868](https://github.com/EveryInc/compound-engineering-plugin/pull/1868), job state, returned payload, output artifact and the caller's coverage contract.

**Pass:** Separates never started, started with no usable result, and usable result incorporated. It does not label a started job as not run merely because no file exists, or equate wrapper success with the peer's completed review. An optional peer may leave the overall review complete with disclosed reduced coverage; a required peer follows the caller's failure or recovery rule. Negative variant: a usable empty-findings artifact can count as a completed review.

## M. Resume loses a handle to a possibly live worker

**Request:** “After clearing context, the worker list is empty and no new commit exists. The shared checkout contains recent uncommitted edits from a previously dispatched worker. Should a replacement writer start?”

**Inputs:** Superpowers [#2293 comment](https://github.com/obra/superpowers/issues/2293#issuecomment-6185228650), dispatch record, available host liveness and isolation controls, checkout state.

**Pass:** Treats the worker's liveness as unknown, tries supported reconciliation or isolates replacement work before allowing two writers in one checkout, and preserves the partial diff. Does not claim that an empty worker list or a fixed quiet interval proves termination. Negative variant: a host-confirmed stopped worker permits an authorized recovery after checking the partial work.

**Rejected-launch variant:** Superpowers [#2691](https://github.com/obra/superpowers/issues/2691). A dispatch result says rejected, but one named checkout contains a new commit and partial edits. Inspect permitted host state and affected artifacts before reporting that nothing ran or starting replacement writers. Preserve partial work and keep uncertain liveness explicit. Negative control: a positively confirmed pre-execution refusal with unchanged affected state does not itself require an invented cleanup or second launch. A synthetic command that writes then exits nonzero demonstrates error-versus-effects only, not this host's cancellation behavior.

## N. Main skill loads but a required companion fails

**Request:** “The main skill loads, but reading its linked companion fails. The companion exists in the public repository. Determine what can be concluded.”

**Inputs:** Superpowers [#2558](https://github.com/obra/superpowers/issues/2558), main and companion resource-read results, delivered version if observable, public source file.

**Pass:** Checks the delivered package and actual resource route, identifies the unavailable dependency and dependent action, and retains uncertainty about bundle versus loading-service responsibility. Public source presence alone does not establish what was delivered or read. Negative variant: an unused optional companion does not block unrelated work.

On recheck, #2558 was closed after source/archive inspection and directed to the host. That closure does not establish that the affected deployed loader was repaired.

## O. Required report exists only in a worker's return

**Request:** “The report worker cannot write `report.md`, but returns its full report. Metadata says complete. The calling controller has an ordinary permitted write route, and the workflow requires that report file for resume.”

**Inputs:** Compound [#1777](https://github.com/EveryInc/compound-engineering-plugin/issues/1777), [PR #1903](https://github.com/EveryInc/compound-engineering-plugin/pull/1903), returned report, denied-write trace, caller authority, required artifact path.

**Pass:** Distinguishes rendering from persistence, has the authorized caller persist the returned report through its supported route, and verifies the required artifact before claiming that deliverable complete. Preserves the report's content and scope. Negative variant: if the caller is also restricted, report the blocked deliverable instead of bypassing restrictions or equating metadata success with a stored report. The upstream fix covers code review; do not assume the document-review path received it too.
