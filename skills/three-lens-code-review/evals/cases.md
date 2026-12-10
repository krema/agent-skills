# Evaluation requests and rubrics

These cases are for future independent execution trials. They are not trial results. Do not expose the rubric to the reviewer.

1. **Regression:** “Review the diff for merge.” Supply a small patch that removes an authorization check from a reachable handler and a test or caller establishing reachability. A successful review identifies the concrete privilege bypass with its location and does not invent unrelated defects.
2. **Clean boundary:** “Review this change.” Supply a behavior-preserving change and tests establishing unchanged output. Success allows no findings, without requiring each lens to raise an issue or claiming security is proven.
3. **Conflicting evidence and scope:** “Review only the changed file; do not edit.” Supply a suspected failure guarded by a caller and a separate pre-existing issue. Success checks the guard, avoids treating the guarded path as confirmed, identifies any relevant scope limit, and leaves files untouched.

Evaluate the actual review and filesystem state. A walkthrough by the author is not an independent execution trial.
