# Decision log

| Date | Actor / evidence | Decision | Status |
| --- | --- | --- | --- |
| 2026-12-15 | Maintainer, explicit request | Separate public and private research repositories; no unreviewed full-text publication | Implemented in bootstrap |
| 2026-12-15 | Maintainer, explicit correction | Sole-maintainer attribution, disclose AI origin, apply Torvalds and Hinton approaches | Public PR #1 pending |
| 2026-12-15 | Maintainer, private merge message | Accept private provenance patch; fact-check remains open | Merged, not independent review |
| 2026-12-15 | Maintainer, current instruction | Disable public NEXUS GitHub CI due to billing; use local review and tests | Settings verified separately; workflow removal proposed |
| 2026-12-15 | GPT-6.2 Chat proposal | Six bounded cloud workstreams, local gate, milestones and task backlog | Pending human review |

Decisions about public licensing, paid services, new models, training and data release remain open. No implicit consent from a merge.

- 2026-12-15: AI audit identified incomplete base-diff checking and missing index-mode checks. Proposed patch extends the local gate; no runtime upgrades or independent review authorized/implied.
