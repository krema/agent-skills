# Runtime contract design

Read this when implementing or auditing a controller. These are engineering choices to adapt to the existing system, not a required API or a reproduction of SpecHarness. For source support and limitations, read [specification-evidence.md](specification-evidence.md).

## Define records at the actual trust boundary

| Record | Useful contents | Writer and purpose |
|---|---|---|
| Requirement | ID, source locator/revision, applicability, predicate, precedence, automated coverage disposition | Trusted configuration or reviewed compiler output; defines what is required |
| Check binding | Requirement ID, provider capability, validator revision, supported input scope, qualification cases | Controller configuration; caller data cannot replace it |
| Observation | Subject identity, immutable snapshot/version, input/configuration versions, provider provenance, result and diagnostic | Bound observer/validator channel; supports a narrow predicate |
| Acceptance record | Requirement ID, checked versions, result, provenance/event ID | Controller state store; can record a validated failure as well as success |
| Release decision | Specification revision, complete active required set, accepted snapshot, dependency versions | Finalization mechanism; identifies exactly what may be released |

Use equivalent existing types rather than introduce a parallel registry. Keep diagnostic events separate from acceptance facts. Avoid accepting arbitrary caller-supplied file paths as trusted evidence. A path may name a different object after rename, symlink replacement, or mount changes. Hashes support identity checks but do not authenticate the producer.

Disposition describes automation coverage, not the importance of the source requirement. A subjective mandatory condition can remain pending human judgment or another agreed review mechanism. It cannot become optional solely because a deterministic validator is unavailable. If the requested output is only a design, report this as a design dependency without executing the eventual workflow.

## Separate the interfaces

The task agent can propose actions, candidates, repairs, or completion. Give it only the capabilities appropriate to that interface. Keep the acceptance store, provider configuration, validator implementation, and release credential outside its write authority in the deployed environment. A private class attribute or second model in the same writable environment does not create this separation.

Distinguish two questions:

1. May this action be attempted under the current instructions and permissions?
2. Did its observable result satisfy the relevant predicate?

An allow decision answers the first. A zero exit code may demonstrate execution, but does not by itself answer the second. Use artifact parsing, tests, a state query, or another suitable observer for the property in question. A solver can check encoded constraints when the domain fits, but specification translation and omitted premises still require review. Ordinary validators are preferable when they directly express the condition.

For prevention, inventory tools, raw filesystem/network access, delegated capabilities, retries, initialization, and recovery that can reach the protected effect. Normalize arguments without broadening their meaning; unknown actions on a governed surface need a deliberate decision. Keep explicit out-of-scope actions under the existing base policy. If an alternate route remains reachable, fix it or reduce the preventive claim. Staging is a fallback only when it confines all relevant effects until validation.

When authorizing command text, bind the decision to the interpretation actually dispatched. Checking one tokenization and then letting a shell interpret the original text can change the permitted operations. Direct dispatch of a checked structured plan is one option; also bind the resolved executable and relevant environment, and inspect utility options that can introduce effects. Test both prohibited effects and legitimate syntax. A parser result or command-name allowlist alone does not establish the claimed boundary.

When validating coverage or a prevention claim, reconcile recorded attempts and controller decisions with independently observed effects. Match action identities, targets and observation windows; a denial record does not establish that the effect was prevented. A missing event establishes absence only when the observer's relevant coverage and health are established; otherwise report the result as indeterminate. Keep measured coverage separate from correctness of the policy decision. Use an observer appropriate to the effect; this does not require a particular monitoring product.

## Commit and release against a stable subject

One possible control flow is:

```text
capture an immutable candidate and its declared inputs
load applicable requirements from the current trusted specification
invoke bound checks against that candidate

in a serialized controller operation:
    confirm specification, bindings, required set, and dependencies still match
    reject obsolete observations or retry against the current state
    persist admissible measured results with provenance and an audit event
    recompute satisfaction, including dependency validity
    if every required acceptance condition is established:
        bind release to this exact snapshot and specification revision
    otherwise:
        return precise failed, unresolved, or stale conditions
```

The same scheme can use immutable objects, a database transaction, compare-and-swap, or an existing workflow engine. Select the mechanism from its documented guarantees. Database atomicity protects records in that database; it does not atomically publish an unrelated file or complete a remote request. If state spans systems, design operation identity and reconciliation for ambiguous outcomes before retrying an effect. Do not infer exactly-once remote execution from a local transaction.

Dependencies commonly include artifact bytes and identity, task inputs, source specification, schema/configuration, validator build, relevant environment, and upstream acceptance facts. Track the dependencies the check actually uses. Unknown versions yield unresolved validity, not an assumed match. Preserve historical results while preventing obsolete ones from supporting release. Cyclic dependencies need an explicit interpretation; detect an accidental cycle rather than treating it as success.

An unavailable check can leave a historically valid result intact for audit, but eligibility must be recomputed from current prerequisites. If a check depends on live state and that state cannot be established, old success cannot certify the present. For immutable artifacts with unchanged complete dependencies, evidence reuse can be appropriate.

## Qualification and recovery

For a policy that allows recovery after a blocked action, record the attempted request separately from completed effects. Rejection does not mean the effect happened. Preserve approval, revocation and task scope needed to assess the next request; resetting state can erase that evidence. If the source contract requires aborting on rejection, retain that terminal behavior instead.

Write expected outcomes from the source contract before running qualification. Include valid alternate representations so the validator does not merely recognize a reference output. Test missing inputs, malformed values, boundary values, provider errors, and targeted violations. Freeze or version the qualified binding. Changes to its behavior require affected qualification and evidence refresh.

When a provider reports an error, preserve the error as diagnostic and keep the requirement unresolved. When it measures a violation, record non-satisfaction and repair the candidate if authorized. Report the difference so the agent does not repair an artifact to compensate for a broken verifier. When evidence or inventory cannot be made trustworthy, return the feasible narrower result and its limitation instead of claiming the original guarantee.
