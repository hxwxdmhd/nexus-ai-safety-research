# AI contribution policy

Every ChatGPT response, Dot report, agent handoff, research note, code patch and commit message must disclose actual model, interface, reasoning setting if verifiable (otherwise unknown), time with timezone, actor/role, scope, inputs or privacy-safe summary, generated portions, human edits, test results and limitations. Do not invent model names, effort or agent execution. Owner-reported and system-verified metadata must be distinguished. No private prompts, credentials or sensitive data in public records.

Contribution categories: human-authored; human-authored AI-polished; human-directed AI-generated; AI-proposed human-approved; AI-generated unreviewed; AI-reviewed; independently human-reviewed. Authorship, merge authorization, factual verification, technical validation and scientific review are separate axes. Record explicit evidence of human review, never imply it from GitHub identity or merge.

Example: maintainer's commit-message draft was polished by ChatGPT; the human performed the merge. This is not equivalent to AI-generated implementation or independent verification.

Follow PROVENANCE.md. For each changed file record content hash and contribution type; preserve previous revisions. Add a dated decision and changelog entry. Full diffs and actual commands with exit codes accompany the PR. Human maintainer alone authorizes merge; independent review remains a separate status.
