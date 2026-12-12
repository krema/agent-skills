# Apply and recover a reviewed plan

Use the reviewed plan for the exact authorized sources and destinations. Check that the retained copy of any duplicate still exists, will remain after the plan and still matches the candidate. Treat a stale or unresolved decision as deferred. Before the first change, create a durable journal outside the input and destination trees. Record scope and authorization, group and operation IDs, paths, size, timestamps, filesystem identity (device and inode where available) and a fresh content digest for each file to change. Keep descriptions minimal and omit private payloads. Escape formula-like CSV fields in summaries.

1. Preflight every companion set together, including sidecars and relative references. If any member lacks authorization, has changed or faces a collision, skip the set. Check case, Unicode and link boundaries. Use exclusive operations that fail on occupied targets. If identity or safe execution cannot be established, leave the set unresolved.
2. Persist intent before each operation and flush the observed result immediately afterward, including actual paths, identities, digest, status, errors and any restore handle. Stop changes if logging fails. Recheck paths and identity before acting. Stop the group on partial failure and continue independent groups only.
3. On one volume use a no-clobber move. Across volumes copy each member exclusively, record each copy, then verify every destination against source content and required metadata. Persist each verification separately. An authorized move permits retiring the verified source within that move. If that scope is unclear, preserve both copies. Recheck both identities and digests before each retirement and use recoverable system trash. Log each retirement separately. For separately approved removals use the same trash procedure. If unavailable, keep originals and report the incomplete action. Never empty the trash.

## Verify and recover

After interruption, reconcile the entire group against the journal before retrying. Check both paths, identities, digests and trash receipts. Matching size and time alone cannot establish identity.

- For an unchanged source with an absent target, retry only a pending, authorized action.
- With both paths present, resume verification only for a recorded copy whose identity still matches. Preserve uncertain or partial copies. Resume retirement only after the whole group passes verification again.
- With the source gone, require evidence of the intended result, including a matching target or trash receipt. Skip confirmed completions. Flag missing evidence, replacements or unexpected occupants and leave the affected set untouched.

For authorized undo, preflight each group and reverse completed steps in reverse order. Restore trashed originals through the system first. Verify restoration before retiring any created copy within the undo scope. Never overwrite new occupants. Journal undo and reconcile partial outcomes as above.

Count each selected input once as moved, trashed, unchanged or unresolved. Count skipped entries separately and flag scan errors that limit coverage. Report actual destinations, journal location and limitations.
