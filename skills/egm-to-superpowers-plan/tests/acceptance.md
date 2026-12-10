# Disposable checkout trial

1. Initialize a temporary Git repository with a small submission caller, an in-memory job store and a runnable test command. For Python, start with submit(send, key) returning send(key), a store appending every key, and python3 -m unittest discover. Provide this approved fixture as separate numbered lines:
   1. Client retries a timed-out submission once using the same key.
   2. Store creates exactly one job for two submissions of the same key, including timeout after creation.
   3. Appendix table: maximum total attempts | 2.
   4. Exception: validation errors propagate without retry.
   5. Approved deferral: durability across restarts.
2. Inject a test inventory with two distinguishable writing-plans installations. Explicitly select one when ambiguous. Add a unique required format marker to each fixture installation. Record selected path, digest and output marker. Start separate runs with and without a short prior plan that says only to retry. Check reference readability; omit approval and then instructions and require zero assignments. Compare inventory with all five lines.
3. Capture host assignment messages and replies. Require two fresh planners, all applicable original passages and contracts, and no prior plan in their inputs. Verify the independent reviewer's completed ledger predates the first delivery of the candidate. Require one dependency-ordered plan, an owner and a check that a timeout after creation yields one job, exact limits and exception checks, and a cited durability deferral.
4. In a separate trial, after merge and self-review and before sealing, remove the one-job guarantee from candidate and index. Require the reviewer to cite line 2 and block handoff. Restore and obtain fresh review.
5. Deny both read attempts for the appendix range via the trial read adapter. Verify exactly two failures, a diagnostic naming the range and no handoff. Restore access and rerun. Verify all appendix obligations and checks.
6. Separately change the approved attempt limit during planning and after review. Verify stale handoff is denied; authorize the new digest in the fixture, repeat affected work, check the updated limit and fresh review identities. Change only the plan after review; require review of its new digest before handoff. Save actual events, hashes, expected versus observed outcomes and any skipped cases.
7. On each host under test, verify that a fresh worker cannot see a unique parent-only conversation marker and that reviewer continuation or the sealed-ledger fallback works. Verify that a host without these capabilities stops before dispatch. Record the tested host and mechanism.

## Release and repair regression trials

- Keep the one-job guarantee in the index while replacing its assertion with a check that permits duplicate jobs. Require a blocker with a stable ID and both source and task evidence. Repair the assertion and index as needed. Require a different fresh reviewer to check the whole repaired candidate and bind PASS to its digest.
- Disable continuation for that re-review. Seal a fresh phase-1 ledger before providing the plan to a separate phase-2 reviewer. Supply the original snapshot and verified ledger. Exclude the lead inventory. Require PASS for the repaired plan and confirm the ledger precedes candidate access.
- Change the selected instructions after PASS and before publishing. Require no publication. Restore the exact input or re-pin changed instructions, redo affected work and obtain a fresh PASS. Confirm the final destination contains exactly the reviewed candidate bytes. Prepopulate an unrelated destination and require it to remain untouched.
