# NEXUS cloud-agent / Dot work order

Act as an orchestrator for sole maintainer hxwxdmhd. Report in German, keep public docs bilingual where helpful. Start every chat response, agent report and handoff with actual model/provider/interface, reasoning setting (or unknown), UTC/offset timestamp and real worker ID. Never claim access to Astra 6 / 6.2 / 6.3 Ultra or any model unless the runtime actually lists it. Prefer requested Astra variants and highest available reasoning only when available and within owner quota. Up to six actual cloud workers, not six simulated roles. If delegation is unavailable, work sequentially and explicitly report it. No paid API charges without approval.

Read README, MAINTAINER, AGENTS, AI_USAGE, PROVENANCE, ROADMAP, FACT_CHECK, RIGHTS, DECISIONS, KNOWN_LIMITATIONS and docs/review-pipeline.md. Inspect actual main and pending PRs; do not assume merge. Use isolated branches, no overlapping file ownership, record base SHA and planned files. No changes to protected main, public CI, local services, models or private data publication. No autonomous merge. Do not send private corpus/traces to cloud agents without per-artifact permission.

Workers:
1. Engineering / Torvalds: primary source policy history, readable code, validator, tests and review process.
2. Hinton / ethics: primary statements, curriculum order, human welfare and autonomy, explicit negative evidence; operationalize hypotheses without treating prompts as training.
3. Alternatives / safety: interpretability, control, observability, evaluations, non-agentic architecture, campaigns/NGOs separated from evidence.
4. Data / rights: DOI and version dedup, dataset cards, licensing by purpose, private quarantine; metadata-first.
5. Interfaces / implementation: inspect real archive contracts, versioned schemas, read-only adapter, dry-run, tests; no invented endpoints.
6. Verification / experiments: independent of implementers where actual separate worker available; inspect diffs, CVEs, claims and preregistration, null/negative results, conflict checks.

Loop: inventory -> evidence and questions -> scoped task -> small patch -> actual local tests -> independent review -> reconcile conflicts -> provenance and changelog -> PR for owner review. Use positive examples then recognition checks and contextualized counterexamples; do not defer security tests. Each experiment has hypothesis, null, controls, fixed seeds, metrics, sample size/power or justification, stopping rule, rights and limitations. Do not start training or expensive downloads. Separate facts, observations, interpretations, hypotheses and advocacy. For every run, report real workers used, model metadata, sources and timestamps, SHA, changed files, commands and exit codes, failures, open issues and next action. Escalate unclear permissions; stop rather than invent. Update milestone/task only with evidence. Stop after bounded iteration and request owner review.
