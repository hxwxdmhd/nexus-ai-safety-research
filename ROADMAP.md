# Roadmap (proposed, maintainer review pending)

No deadlines, completion claims or resource spending implied. GitHub milestones track acceptance; an issue being created is not implementation.

| Milestone | Outcome / acceptance |
| --- | --- |
| M0 — Transparency and foundations | Sole-maintainer note, AI provenance, changelog, local tests, documented review workflow; approval and fact-check states distinct |
| M1 — Evidence and rights | Verified source registry with dates/DOIs, claims and counterevidence; per-artifact rights, deduplication, separate local/private/public eligibility |
| M2 — Data and interfaces | Versioned schemas, read-only archive adapters, dry-run import and safe export, reproducible tests; no secrets or unreviewed material uploaded |
| M3 — Experimental methods | Preregistered Torvalds/Hinton comparisons, activation and behavior studies with controls, seeds, nulls and stopping rules; no model training until authorized |
| M4 — Public release and maintenance | Human review, provenance, independent replication where possible, CVE and regression review, accessible docs, rights-approved releases |

## Current baseline (2026-12-15)
Public main: e352fc1 (initial bootstrap); PR #1 e4dfd9f (provenance proposal). Private main: bf08622 (human merge, fact-check open). Public catalog has 22 seed links and 8 initial research questions, not independently verified. Private archive seed: 100 bibliographic records. No verified live integration, completed experiments, licensed training corpus or independent scientific review. Public hosted CI failed; local tests substitute as evidence, not equivalent independent CI.

## Priorities
M0 before expanding publication. M1 and M2 can progress in isolated branches. M3 design only until rights, data split, budget and approvals exist. M4 depends on verified outputs. Review changes in small patches and record blockers rather than inventing progress.
