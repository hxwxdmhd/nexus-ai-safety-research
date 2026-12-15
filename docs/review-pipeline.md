# Local review and test pipeline

GitHub Actions is intentionally disabled for the public NEXUS repository. Do not re-enable it without maintainer approval. Preserve human review and branch protection; the unavailable hosted status check must not block local-review-only workflow. No automatic merge.

1. Fetch origin, record baseline SHA and inspect branch status; use isolated branches/worktrees per worker.
2. Review upstream sources, permissions, data rights, architecture and scope before edits; positive examples then contextualized failures as applicable.
3. Implement a small patch; stage only intended files; update changelog and provenance.
4. Run from repository root: `python scripts/local_review.py --base origin/main`. Record command, tool versions, exit codes, stdout, timestamp and scope. Output is local evidence, not an independent review.
5. Check full staged diff, conflicts, regressions, sensitive paths, source claims, third-party dependencies and current advisories (OSV, NVD, Python/Git/GitHub CLI official advisories). No network scanner or new dependency installation without authorization. If no external dependencies exist, state that scope; runtime/toolchain CVEs still require version-specific review. Do not claim a clean CVE result when offline or unverified.
6. Independent reviewer checks claims and behavior, reruns tests and labels unresolved findings; severe vulnerabilities remain private until responsible disclosure.
7. PR includes exact base/head SHAs, full diff, test output and limitations, AI provenance and human-review status. Maintainer decides whether to merge. Re-run after conflict resolution or patch changes.

The local script performs syntax parsing, unittest, catalog/provenance checks, staged diff whitespace checks, conflict-marker checks and prohibited tracked artifact checks. It is not a full secret scanner or vulnerability scanner. No automatic uploads, merges, downloads or installs.

The gate also verifies that the resolved base is an ancestor, checks the entire base-to-index diff, rejects unmerged index entries, symlinks/submodules and non-ignored untracked files. Run only trusted, reviewed code in an isolated environment; ignored files, runtime imports, hooks, secrets and CVEs are not comprehensively screened. A successful test is not a security certification.

Record exact command argv and exit codes in provenance.json execution_evidence, with tested commit or index tree, timestamp and evidence source. A final run after evidence-only changes must be reported separately in the PR. Unknown historical results stay unknown.
