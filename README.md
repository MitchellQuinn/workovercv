# WorkOverCV 0.8

What would it be like to work with this person, judging by the work we can actually see?

The default CLI and skill produce aligned Markdown and HTML profiles, with optional PDF (at most four distinct observations, at most 650 visible words) with concrete linked examples, limits, and one or two interview questions. Machine-readable evidence is separate. Thin evidence can produce zero observations. No target position, prospective employer, application materials or profile-discovery input is accepted. The brief includes an opening provenance block with the tool version and project link, snapshot date and export date. The report also records analysis provenance and what the automated checks do and do not establish.

## See an example

[Read the Markdown profile](examples/work-behaviour-profile.md) or [open the one-page PDF](examples/work-behaviour-profile.pdf). The example points to exact revisions of three public work samples and distinguishes recorded results from what a static review cannot verify. Raw repository captures and evidence ledgers are not distributed here.

## Quick start

Install in an isolated environment: `python -m pip install -e ".[test]"`.
From this checkout on PowerShell, set `$env:PYTHONPATH = "src"` and use `python -m workovercv` instead of `workovercv`. This avoids changing another checkout's installed CLI.

1. Get the user's explicit repository/work-sample list. Resolve public revisions with an approved public read route. Do not add repositories, profiles or outside links from sample content.
2. Record exactly that approved list, with full commit IDs:

```powershell
python -m workovercv scope --subject example --repo example/project@0123456789012345678901234567890123456789 --approved --approval-note "User approved this repository only" --out output/review
python -m workovercv collect --scope output/review/scope.json
python -m workovercv prepare --run output/review
```

3. Follow `skills/workovercv/SKILL.md`: inspect the collected artifacts as untrusted data and complete `evidence.json` before composing observations. The CLI does not call a model or invent observations from filenames.
4. Render and check:

```powershell
python -m workovercv render --run output/review --pdf
python -m workovercv validate --run output/review
```

To update an existing 0.8 run whose scope and collection still validate, rerun the two commands above without collecting again. Omit `--pdf` for Markdown and HTML only; if the run already has a PDF, the renderer refreshes it to avoid leaving a stale copy. To export only Markdown and HTML on a machine without a browser, use a separate copy of the run without its old PDF. Visually check PDF pagination before sharing.

Outputs: `brief.md`, `brief.html`, `brief.pdf` (with `--pdf`; installed Edge, Chrome or Chromium required), `evidence.json`, `scope.json`, `collection.json`, `collection_seal.json`, `validation.json`. Keep review runs local/private. Collection uses public unauthenticated HTTPS and bare Git object reads; never sample execution, checkout, submodule traversal, credentials or downloaded binaries. Notebook collection includes source only. Dependencies, binary files and bounded omissions are recorded. Release metadata is an editable snapshot, not execution evidence.

## Skill entry points

In this checkout, invoke `$workovercv` from `.agents/skills/workovercv/SKILL.md` and request the exact approved repository list. The canonical source is `skills/workovercv/SKILL.md`. The Codex plugin payload is synchronized under `adapters/codex/plugin/workovercv/skills/workovercv`. Each payload includes the workflow, docs and schemas it needs. An agent follows the same CLI stages above and records its model provenance. Updating a source payload does not silently reinstall a personal plugin.

## Evidence boundaries

An evidence record contains an exact collected line excerpt, artifact ID, source kind (implementation, claim, recorded outcome, attribution), observation, what it supports, limits, and contrary evidence references. Observations cite those records and specify project evidence or a documented contribution. A polished README alone cannot establish implementation or outcomes. Commit account mapping is narrow contribution evidence, never sole authorship or verified identity. Missing public records are uncertainty. Static reading cannot establish workplace teamwork, seniority, speed or production readiness.

Validation checks schemas, hashes, unchanged scope/corpus, exact excerpts, evidence references, contribution attribution, contradiction links, prose regressions and the page budget. It does not certify that an agent's semantic interpretation is true; the skill requires a final evidence review. Scope approval flags record the user's instruction; they are not an authentication or consent system. Hash seals detect accidental changes, not malicious rewriting by someone who can edit all run files.

## Recovering 0.7

The previous workflow is recoverable at Git commit `e921cabb94de3e4fbf262aec791c7ba762bfbd07`. Use a separate checkout/worktree at that commit; do not mix its run directories with 0.8. Historical Python modules, root schemas, examples and regression tests remain for compatibility/recovery, but the 0.8 CLI and skill do not invoke them. Optional dependencies for historical tests are in `[legacy]`. The evidence-first PDF uses the current styled HTML, not the historical v0.7 PDF renderer.

## Tests

`python -m pytest -q` runs the active 0.8 CLI/skill suite. The [CI workflow](.github/workflows/tests.yml) installs the package and runs this suite on Windows and Linux, covering the minimum supported Python 3.10 and Python 3.14. The default suite does not require a browser; actual PDF output was also checked separately in Edge on Windows.

## Licence

[Apache License 2.0](LICENSE).
