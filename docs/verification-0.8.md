# Version 0.8 verification

The active CLI/skill suite passed 26 tests on Windows with Python 3.14.6. It covers the entire scope/collect/prepare/render/validate entry point with static adversarial fixtures, including unsupported polished documentation, contrary evidence, ambiguous authorship, forged attribution metadata, changed scope/corpus, exact line excerpts, prohibited extra fields, page limits, private/renamed repositories and truncated public trees. The canonical, .agents and Codex plugin skill payloads match.

Two separately approved public testbeds completed the same workflow and passed final validation. Their briefs, evidence, source captures and comparison remain outside this repository as local/private review artefacts. No case-specific production rules or third-party testbed code were added.

An isolated local virtual environment installed the editable console command; it rendered and validated both runs. A local wheel built successfully, included both JSON schemas and validated both runs after installation into a separate target directory. No global/personal plugin installation was changed.

The broad opt-in historical 0.7 suite produced 42 passes and 48 failures at the retired PDF layer because native libgobject/Pango was unavailable. The active default test target is the 0.8 suite; historical tests can be requested explicitly with `python -m pytest tests -q` after installing the legacy optional and native dependencies. PDF migration is outside this version.

A fresh Codex/Claude host activation of the plugin was not exercised. The checked skill workflow was followed from the source .agents payload, with matching packaged instructions, and through the module and installed console entry points. Structural and wording checks do not replace reviewer judgement about evidence entailment or authorship.
