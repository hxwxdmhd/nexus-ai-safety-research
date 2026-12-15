# Authorship and provenance

This is a single-maintainer project owned and directed by hxwxdmhd, not a team. AI is a tool, not a co-founder, human contributor, independent reviewer or signatory.

The initial repository files were produced by ChatGPT (GPT-6.2, Chat). The owner identifies the initial session as "ChatGPT 6.2 High (Chat)"; the effort setting is owner-reported, not independently verifiable by this agent. Exact per-file generation timestamps were not captured in the initial session. Git author/committer timestamps are known and are not generation timestamps. No human review or human authorship is inferred from Git account attribution.

See provenance.json for original commit and per-file origin, SHA-256 of Git blob contents, recorded timestamps, current patch provenance and review status. The ledger cannot hash itself without recursion: it is covered by its Git commit and explicitly listed as a self-reference exception. Imported bibliographic fields remain attributable to their external sources; AI-created export structure is not original authorship of research papers.

For every contribution: identify human author/maintainer and actual AI tools/model (state unknowns), interface, effort setting and its evidence, date/time with timezone, affected portions, prompt or privacy-safe summary, source links, commands/results, known defects and review status. Store private prompts/logs locally if lawful; do not expose secrets or personal data. A summary is not a full transcript. Never fabricate missing timestamps, settings, citations or approval. No AI DCO signoff. Keep prior versions and corrections, do not rewrite history to hide mistakes.

Run `git add <changed files>` then update provenance ledger and stage it; run `python scripts/validate_provenance.py`. The local gate checks the staged Git tree against the ledger. Hash consistency is not proof of truthful attribution, license or scientific quality. Admin must review these separately.

## Expanded attribution
See AI_USAGE.md for distinct human/AI contribution types, commit-message polishing, decision records and separate factual/technical/scientific reviews. Public hosted CI is disabled; the local gate validates the staged tree. A human-reviewed claim requires named reviewer, timestamp and review evidence; metadata alone cannot authenticate that evidence.

## Execution evidence (Codex P1 correction)
The ledger execution_evidence array records exact argv, observed exit codes (null if unknown), results, timestamp meaning and the tested commit or staged tree. Retrospective entries explicitly identify their evidence source and gaps. After validating a candidate tree, record its evidence in the ledger and stage it; a final verification of the resulting tree is reported separately in the PR to avoid self-reference. Do not claim that adding evidence leaves the tested tree unchanged. Review failure/unknown outcomes rather than overwriting them. The validator checks structure, not authenticity or completeness of a claimed execution transcript.
