# Known limitations

- Initial per-file generation timestamps were not captured; Git commit times are not token-generation times.
- Initial High reasoning setting is owner-reported; current effort not independently available.
- Source register is a seed list, not verified claims; no independent scientific or human code review established.
- The provenance validator checks structure and hashes, not the truth of attribution. Even review-evidence fields cannot authenticate an asserted review.
- Local tests are not hosted CI or independent security certification. CVE checks depend on current installed versions and advisory access.
- No full archive rights review, live API integration, training run or empirical Hinton/Torvalds result.
- Public GitHub Actions disabled at maintainer request; future reactivation requires explicit approval.
- Cloud-agent availability and actual model/effort must be verified by the orchestrator. No simulated workers presented as real.

- Local gate does not comprehensively inspect ignored files, import paths, hooks or secret patterns; use an isolated trusted checkout. Host toolchain advisory review remains open and must precede processing untrusted contributions.
