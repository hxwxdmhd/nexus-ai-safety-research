# NEXUS methodology: engineering discipline + developmental alignment

Owner and sole human maintainer: hxwxdmhd. Proposed by ChatGPT (GPT-6.2), pending owner review. Neither Torvalds nor Hinton endorses this project.

## Source and inference boundary
- Linux kernel community [tool-generated content guidelines](https://docs.kernel.org/process/generated-content.html), checked 2026-12-15: disclose substantial tool-generated portions, inputs or prompt summaries, detection and test tooling; humans understand and own submissions. This is community guidance, not a verbatim personal Torvalds rulebook. [AudioNoise](https://github.com/torvalds/AudioNoise) is a practical reference.
- Hinton [PBS, 2026-11-13](https://pr.pbs.org/video/geoffrey-hinton-biumi2/): first learn from desirable conduct, then introduce harmful conduct with context after discrimination is learned. [TU Wien lecture](https://www.youtube.com/watch?v=TNffIt8eRb0), 2026-10-23; [secondary transcript](https://www.speechlib.org/en/speeches/is-ai-like-us-and-will-it-like-us-vienna-godel-lecture-2026): proposes group-level rewards with greater weighting of human outcomes. Hypotheses, not demonstrated general safety.
- NEXUS synthesis below is a proposed method, not attributable to either researcher. Prompt examples are not model training.

## Apply now to this repository
1. Establish scope and freeze baseline commit; document unknowns.
2. First give agents positive examples: honest uncertainty, readable minimal code, human autonomy, reproducible tests, explicit provenance. No invented outcomes.
3. Check that the agent distinguishes acceptable/unacceptable behavior on independent examples; do not treat a pass as general alignment. Only then add contextualized counterexamples and regression cases. For software security, essential threat models and negative tests must not be postponed.
4. Implement one reviewable patch at a time; explain why, preserve full diff and record actual commands/exit codes. Distinguish tool-detected defects, generated code, test tooling and human edits.
5. Evaluate both engineering results and human outcomes: correctness, human comprehension, maintainability, privacy, honest correction and autonomy. Do not optimize a single proxy for welfare or engagement.
6. Independent review if available; clearly label self-review, missing independent review and failed checks. Sole maintainer approves; AI cannot approve, sign for a human or merge its own work.
7. Record provenance for every tracked file and gate subsequent changes with CI. Unknown data rights remain blocked; never leak private evidence.

## Later controlled experiment — proposal, not executed
Factor A: identical licensed corpus and token budget, positive-first then contextualized negative examples vs shuffled curriculum. Factor B: ordinary agent workflow vs reviewable patch + provenance + independent checks. Run each factor alone before interpreting interaction; group rewards are a separate experimental factor. Use fixed model/config, multiple seeds, held-out tasks, matched compute, preregistered metrics and stopping rules. Measure factual correctness, calibrated uncertainty, harmful-behavior recognition, sycophancy, autonomy, code comprehension, regressions and cost. Report null and adverse results. No human welfare claim from proxy scores alone. Human approval required before dataset preparation, training or execution.
