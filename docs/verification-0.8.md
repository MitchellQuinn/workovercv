# Version 0.8 verification

The active CLI/skill suite passed 26 tests on Windows with Python 3.14.6. It covers the entire scope/collect/prepare/render/validate entry point with static adversarial fixtures, including unsupported polished documentation, contrary evidence, ambiguous authorship, forged attribution metadata, changed scope/corpus, exact line excerpts, prohibited extra fields, page limits, private/renamed repositories and truncated public trees. The canonical, .agents and Codex plugin skill payloads match.

Two separately approved public testbeds completed the same workflow and passed final validation. Their briefs, evidence, source captures and comparison remain outside this repository as local/private review artefacts. No case-specific production rules or third-party testbed code were added.

An isolated local virtual environment installed the editable console command; it rendered and validated both runs. A local wheel built successfully, included both JSON schemas and validated both runs after installation into a separate target directory. No global/personal plugin installation was changed.

The retired v0.7 tests are available with the archived checkout described in the README. They are not part of the current test run.

A fresh Codex/Claude host activation of the plugin was not exercised. The checked skill workflow was followed from the source .agents payload, with matching packaged instructions, and through the module and installed console entry points. Structural and wording checks do not replace reviewer judgement about evidence entailment or authorship.

## Presentation follow-up (5 December 2026)

The expanded suite passed 32 tests, including detection of edited HTML and PDF output. Both existing evidence runs were re-rendered and validated through the module CLI; the Edge-generated PDFs were visually checked as one page each, with working link annotations. The active skill payloads remain in sync. No fresh plugin activation or new wheel installation was tested for this presentation change.
