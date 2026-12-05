# WorkOverCV adapter (0.8)

Invoke the bundled workovercv skill with an explicit approved public repository list. Use the matching checkout's runtime, preferably `PYTHONPATH=src python -m workovercv` (PowerShell: set `$env:PYTHONPATH = "src"` first). Follow scope, collect, prepare, evidence review, render, validate. See ../../README.md and the skill payload for exact arguments and boundaries.

The Codex plugin source is adapters/codex/plugin/workovercv. Existing install scripts copy this payload into a personal plugin, but installation is a separate action and is not needed for source-checkout use. Start a new host session after installing to discover a changed personal plugin. No global installation or plugin activation is implied by source tests.

Legacy reports use a different contract; recover the 0.7 base commit in a separate checkout. The 0.8 renderer creates Markdown and HTML; add `--pdf` to use an installed Edge, Chrome or Chromium browser to export the same HTML layout. This is distinct from the retired 0.7 PDF pipeline. Claude host activation remains unverified.
