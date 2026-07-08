# Work Behaviour Profile Report

*Generated with the ”WorkOverCV” agentic workflow, available at: https://github.com/MitchellQuinn/workovercv*

## Scope and Evidence Base

Candidate URL: https://github.com/MitchellQuinn
Repositories reviewed: 5
Artifacts reviewed: 946
Repository names: workovercv, agent-working-ledger, skilldoctor, claimlint, bounded-monocular-perception
The report is based on 946 collected artifact(s), 70 evidence record(s), and bounded chronology inputs from public or local repositories.
This is not a hiring decision record, ranking, background check, or pass/fail assessment.
Private, company, and uncollected work may not be visible in the reviewed repository evidence.
Analysis model information: Deterministic WorkOverCV rubric analysis; no LLM model used.

## How to Use This Report

Use this report as a conversation guide, not a hiring decision record. The strongest use is to identify what to ask about: which artifacts to inspect, which working behaviours appear repeatedly, and which evidence gaps should be clarified through discussion.

## Executive Work Profile

Across 946 collected artifact(s) from 5 repository record(s), the reviewed work suggests an engineer who tends to make technical work inspectable: project purpose, boundaries, reviewer context, and packaging are repeatedly externalised into durable artifacts. The strongest pattern is systems-oriented work made reviewable through runnable code surfaces, service, platform, or integration surfaces, tests, metrics, manifests, or evaluation records, data, ML, or operational workflow records, project structure that supports later modification, and experiment, model, notebook, or failure-analysis traces. Confidence is strongest for documentation and handoff habits, system-boundary habits, implementation habits, and validation habits. Public evidence remains weaker for live collaboration, operational pressure, and private or company work unless those traces are present in the collected corpus. Evidence gaps are explicit: 3 follow-up area(s) bound interpretation rather than serving as adverse conclusions.

## Observed Work Behaviour Signals

### 1. Makes technical work inspectable for reviewers

Category: documentation_and_handoff
Evidence: Reviewer-facing documentation explains purpose, usage, boundaries, or operating assumptions. The evidence bundle contains 5 artifacts across 3 repositories, including readme, technical writeup, and architecture document; reviewers can quickly understand purpose, setup, and stated limits.
Implication: This suggests a working style that values external legibility, explicit context, and reviewer handoff.
Confidence: high
Caveats: Public documentation does not directly prove workplace team handoff behavior.
Evidence references: ev-001-documentation-reviewer-context-01, ev-001-documentation-reviewer-context-02, ev-001-documentation-reviewer-context-03, ev-001-documentation-reviewer-context-04, ev-001-documentation-reviewer-context-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-001-documentation-reviewer-context-01 | mitchellquinn-workovercv | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-03 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-04 | mitchellquinn-agent-working-ledger | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-05 | mitchellquinn-skilldoctor | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |

### 2. Externalises system boundaries and contracts

Category: system_design
Evidence: Architecture, contract, and configuration artifacts expose design intent, workflow boundaries, or runtime interfaces. The evidence bundle contains 5 artifacts across 4 repositories, including architecture document, technical writeup, and configuration file; technical reviewers can probe design tradeoffs and ownership boundaries.
Implication: This suggests a tendency to make system shape and operating constraints explicit before or during implementation.
Confidence: high
Caveats: Repository artifacts show documented boundaries but do not prove how these decisions were negotiated in a team.
Evidence references: ev-002-architecture-explicit-boundaries-01, ev-002-architecture-explicit-boundaries-02, ev-002-architecture-explicit-boundaries-03, ev-002-architecture-explicit-boundaries-04, ev-002-architecture-explicit-boundaries-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-002-architecture-explicit-boundaries-01 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-03 | mitchellquinn-workovercv | schemas/run_manifest.schema.json | configuration_file | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-04 | mitchellquinn-claimlint | docs/architecture.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-05 | mitchellquinn-bounded-monocular-perception | documents/specifications/Live Inference Pipeline - Architecture Sketch v0.3.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |

### 3. Translates ideas into runnable, inspectable systems

Category: implementation_execution
Evidence: Implementation artifacts expose concrete runtime behavior rather than only project descriptions. The evidence bundle contains 5 artifacts across 3 repositories, including source code, inference script, and training script; technical reviewers can inspect how ideas are translated into runnable code.
Implication: This suggests a working style oriented toward executable artifacts that reviewers can inspect and run.
Confidence: high
Caveats: Static source inspection does not prove production runtime reliability or operational ownership.
Evidence references: ev-003-implementation-inspectable-runtime-01, ev-003-implementation-inspectable-runtime-02, ev-003-implementation-inspectable-runtime-03, ev-003-implementation-inspectable-runtime-04, ev-003-implementation-inspectable-runtime-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-003-implementation-inspectable-runtime-01 | mitchellquinn-bounded-monocular-perception | scripts/analyze_brightness_run.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-02 | mitchellquinn-skilldoctor | src/skill_doctor/infer_contract.py | inference_script | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-03 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/train.py | training_script | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-04 | mitchellquinn-claimlint | src/claimlint/classify_claims.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-05 | mitchellquinn-claimlint | src/claimlint/cli.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |

### 4. Adds validation gates around technical claims and runtime behaviour

Category: validation_and_reliability
Evidence: Test and CI artifacts provide direct evidence of reliability checks and validation gates. The evidence bundle contains 5 artifacts across 4 repositories, including test file and ci workflow; reviewers can route the conversation toward validation habits instead of relying on repository size.
Implication: This suggests a habit of surrounding implementation work with repeatable checks.
Confidence: medium
Caveats: Repository tests show public validation behavior, not the full reliability practices used in private or deployed systems.
Evidence references: ev-004-testing-validation-gates-01, ev-004-testing-validation-gates-02, ev-004-testing-validation-gates-03, ev-004-testing-validation-gates-04, ev-004-testing-validation-gates-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-004-testing-validation-gates-01 | mitchellquinn-workovercv | tests/test_analyze.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-02 | mitchellquinn-agent-working-ledger | .github/workflows/ci.yml | CI_workflow | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-03 | mitchellquinn-agent-working-ledger | tests/test_awl_assets.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-04 | mitchellquinn-claimlint | tests/test_claim_extraction.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-05 | mitchellquinn-skilldoctor | tests/test_cli_audit.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |

### 5. Prefers measured evidence over assertion

Category: measurement_and_evaluation
Evidence: Evaluation, model, run, or data manifest artifacts make measurement workflow and benchmark context inspectable. The evidence bundle contains 3 artifacts across 2 repositories, including evaluation script, model card, and run manifest; applied-ML reviewers can ask targeted questions about metric validity and evaluation design.
Implication: This suggests a tendency to support technical claims with measurement artifacts and reproducibility context.
Confidence: medium
Caveats: Metric artifacts need domain review before being treated as proof of model or system quality.
Evidence references: ev-005-evaluation-measurement-artifacts-01, ev-005-evaluation-measurement-artifacts-02, ev-005-evaluation-measurement-artifacts-03

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-005-evaluation-measurement-artifacts-01 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/evaluate.py | evaluation_script | Selected because it exposes measurement, benchmark, model, data, or run context. |
| ev-005-evaluation-measurement-artifacts-02 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.1/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Selected because it exposes measurement, benchmark, model, data, or run context. |
| ev-005-evaluation-measurement-artifacts-03 | mitchellquinn-workovercv | claimlint/workovercv-20260618-1447Z/run_manifest.json | run_manifest | Selected because it exposes measurement, benchmark, model, data, or run context. |

### 6. Structures projects for modification and handoff

Category: maintainability
Evidence: Configuration, source organization, and supporting documentation expose maintainability-relevant project structure. The evidence bundle contains 5 artifacts across 4 repositories, including configuration file, source code, technical writeup, and architecture document; founders can inspect whether the work is organized for handoff and repeated modification.
Implication: This suggests attention to project shape, repeatable setup, and future modification.
Confidence: high
Caveats: Public structure does not prove long-term maintenance in a production organization.
Evidence references: ev-006-maintainability-project-structure-01, ev-006-maintainability-project-structure-02, ev-006-maintainability-project-structure-03, ev-006-maintainability-project-structure-04, ev-006-maintainability-project-structure-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-006-maintainability-project-structure-01 | mitchellquinn-workovercv | pyproject.toml | configuration_file | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-006-maintainability-project-structure-02 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/config.py | source_code | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-006-maintainability-project-structure-03 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-006-maintainability-project-structure-04 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-006-maintainability-project-structure-05 | mitchellquinn-agent-working-ledger | pyproject.toml | configuration_file | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |

### 7. Explores uncertain technical spaces while preserving traceability

Category: experimentation_and_learning
Evidence: Research, experiment, model-card, notebook-source, or failure-analysis artifacts expose exploratory workflow and tradeoff records. The evidence bundle contains 2 artifacts across 1 repository, including failure analysis and model card; research-oriented reviewers can discuss experiment design, iteration, and failure analysis.
Implication: This suggests comfort with uncertain technical spaces when there is a visible trail of experiments and tradeoffs.
Confidence: medium
Caveats: Notebook source and experiment traces are static evidence; WorkOverCV does not execute them or validate omitted outputs.
Evidence references: ev-007-research-experimentation-trace-01, ev-007-research-experimentation-trace-02

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-007-research-experimentation-trace-01 | mitchellquinn-bounded-monocular-perception | failure-analysis/failure-analysis-index.md | failure_analysis | Selected because it preserves experiment, notebook, model-card, or failure-analysis context. |
| ev-007-research-experimentation-trace-02 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.1/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Selected because it preserves experiment, notebook, model-card, or failure-analysis context. |

### 8. Packages technical work so other people can understand and interrogate it

Category: product_packaging
Evidence: Product or reviewer-positioning artifacts show how the work is packaged, explained, or made usable by others. The evidence bundle contains 5 artifacts across 3 repositories, including readme, technical writeup, and configuration file; reviewers can identify whether the work is framed for users, reviewers, or adapter consumers.
Implication: This suggests attention to audience, usage context, and public inspectability.
Confidence: high
Caveats: Public packaging does not by itself prove user adoption or product-market fit.
Evidence references: ev-008-product-reviewer-positioning-01, ev-008-product-reviewer-positioning-02, ev-008-product-reviewer-positioning-03, ev-008-product-reviewer-positioning-04, ev-008-product-reviewer-positioning-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-008-product-reviewer-positioning-01 | mitchellquinn-workovercv | README.md | README | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-008-product-reviewer-positioning-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-008-product-reviewer-positioning-03 | mitchellquinn-skilldoctor | workflows/skill_audit.yml | configuration_file | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-008-product-reviewer-positioning-04 | mitchellquinn-agent-working-ledger | README.md | README | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-008-product-reviewer-positioning-05 | mitchellquinn-skilldoctor | README.md | README | Selected because it packages the work for technical readers, users, or adapter reviewers. |

### 9. Uses automated checks as reviewable strategy evidence

Category: test_strategy_and_automation
Evidence: Test, CI, smoke, integration, or test-strategy artifacts make automated verification workflow visible. The evidence bundle contains 5 artifacts across 3 repositories, including test file, ci workflow, technical writeup, and configuration file; reviewers can discuss test strategy and automation without treating public tests as complete quality proof.
Implication: This suggests attention to repeatable verification and test strategy that reviewers can inspect.
Confidence: high
Caveats: Public test artifacts do not prove complete quality strategy, production reliability, or private release gates.
Evidence references: ev-009-test-strategy-automation-01, ev-009-test-strategy-automation-02, ev-009-test-strategy-automation-03, ev-009-test-strategy-automation-04, ev-009-test-strategy-automation-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-009-test-strategy-automation-01 | mitchellquinn-workovercv | tests/test_analyze.py | test_file | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-009-test-strategy-automation-02 | mitchellquinn-agent-working-ledger | .github/workflows/ci.yml | CI_workflow | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-009-test-strategy-automation-03 | mitchellquinn-agent-working-ledger | documents/agent-working-ledger-skill-specification-v0.3.md | technical_writeup | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-009-test-strategy-automation-04 | mitchellquinn-workovercv | schemas/explicit_claim.schema.json | configuration_file | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-009-test-strategy-automation-05 | mitchellquinn-claimlint | tests/test_claim_extraction.py | test_file | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |

### 10. Makes data movement and transformation paths inspectable

Category: data_pipeline_engineering
Evidence: Pipeline, ingest, preprocessing, dataset, transform, migration, or data manifest artifacts expose data-flow decisions. The evidence bundle contains 4 artifacts across 3 repositories, including data pipeline and data manifest; data reviewers can inspect data movement, transformation, and manifest evidence.
Implication: This suggests a tendency to turn data movement and transformation work into reviewable, repeatable artifacts.
Confidence: medium
Caveats: Repository data-flow artifacts do not prove data quality, lineage completeness, privacy compliance, or production freshness.
Evidence references: ev-010-data-pipeline-engineering-01, ev-010-data-pipeline-engineering-02, ev-010-data-pipeline-engineering-03, ev-010-data-pipeline-engineering-04

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-010-data-pipeline-engineering-01 | mitchellquinn-bounded-monocular-perception | 02_synthetic-data-processing-v4.0/rb_pipeline_v4/__init__.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-02 | mitchellquinn-bounded-monocular-perception | failure-analysis/incidents/incident-001-live-distance-regression-spike/evidence/traces/20260518T082303Z__f52e263d-69a4-4c6e-8bac-2606831d0659__e0001d54/mask_background_metadata.json | data_manifest | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-03 | mitchellquinn-claimlint | src/claimlint/ingest_markdown.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-04 | mitchellquinn-skilldoctor | src/skill_doctor/ingest.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |

### 11. Connects ML artifacts to operational review surfaces

Category: ml_operations_and_platform
Evidence: Training, inference, evaluation, model-card, run-manifest, data-manifest, or deployment artifacts expose ML operational context. The evidence bundle contains 5 artifacts across 3 repositories, including training script, inference script, evaluation script, run manifest, and configuration file; ML platform reviewers can discuss the handoff between model artifacts, runtime surfaces, and deployment context.
Implication: This suggests attention to the handoff between model work, runtime surfaces, and reproducibility or deployment context.
Confidence: high
Caveats: Static repository artifacts do not prove deployed model reliability, monitoring quality, or production ownership.
Evidence references: ev-011-ml-operations-platform-01, ev-011-ml-operations-platform-02, ev-011-ml-operations-platform-03, ev-011-ml-operations-platform-04, ev-011-ml-operations-platform-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-011-ml-operations-platform-01 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/train.py | training_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-02 | mitchellquinn-skilldoctor | src/skill_doctor/infer_contract.py | inference_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-03 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/evaluate.py | evaluation_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-04 | mitchellquinn-workovercv | claimlint/workovercv-20260618-1447Z/run_manifest.json | run_manifest | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-05 | mitchellquinn-workovercv | schemas/run_manifest.schema.json | configuration_file | Selected because it connects model, data, runtime, evaluation, or deployment context. |

### 12. Communicates technical context for handoff and review

Category: technical_communication
Evidence: Guides, setup notes, architecture docs, tutorials, handoff notes, or technical writeups preserve review context. The evidence bundle contains 5 artifacts across 4 repositories, including technical writeup and architecture document; reviewers can inspect how technical context is preserved for handoff and later review.
Implication: This suggests a working style that externalises technical context for other readers and future maintainers.
Confidence: medium
Caveats: Public technical documentation does not directly prove workplace communication, mentoring, or stakeholder alignment.
Evidence references: ev-012-technical-communication-01, ev-012-technical-communication-02, ev-012-technical-communication-03, ev-012-technical-communication-04, ev-012-technical-communication-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-012-technical-communication-01 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-012-technical-communication-02 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-012-technical-communication-03 | mitchellquinn-claimlint | docs/adapter_contract.md | technical_writeup | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-012-technical-communication-04 | mitchellquinn-agent-working-ledger | docs/anti-patterns.md | technical_writeup | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-012-technical-communication-05 | mitchellquinn-skilldoctor | docs/anti-patterns.md | technical_writeup | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |

### 13. Exposes build and release workflow surfaces

Category: build_release_and_automation
Evidence: Release notes, changelog, CI, build, package, or automation configuration artifacts make release workflow visible. The evidence bundle contains 5 artifacts across 4 repositories, including release artifact, ci workflow, and configuration file; reviewers can inspect build, release, and automation surfaces.
Implication: This suggests attention to packaging, build repeatability, and release context that reviewers can inspect.
Confidence: high
Caveats: Public build and release artifacts do not prove private release authority, incident response, or production deployment ownership.
Evidence references: ev-013-build-release-automation-01, ev-013-build-release-automation-02, ev-013-build-release-automation-03, ev-013-build-release-automation-04, ev-013-build-release-automation-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-013-build-release-automation-01 | mitchellquinn-agent-working-ledger | CHANGELOG.md | release_artifact | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-013-build-release-automation-02 | mitchellquinn-agent-working-ledger | .github/workflows/ci.yml | CI_workflow | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-013-build-release-automation-03 | mitchellquinn-workovercv | schemas/explicit_claim.schema.json | configuration_file | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-013-build-release-automation-04 | mitchellquinn-claimlint | workflows/claim_audit.yml | configuration_file | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-013-build-release-automation-05 | mitchellquinn-skilldoctor | workflows/skill_audit.yml | configuration_file | Selected because it exposes build, release, package, changelog, or automation workflow. |

### 14. Builds integration surfaces for other technical users

Category: integration_and_extensibility
Evidence: Adapter, plugin, extension, SDK, client, example, or integration artifacts expose extension points and integration workflow. The evidence bundle contains 5 artifacts across 4 repositories, including integration artifact, technical writeup, and configuration file; reviewers can inspect adapter, SDK, plugin, client, or extension surfaces.
Implication: This suggests attention to connection points where other systems or developers need to connect, extend, or embed the work.
Confidence: high
Caveats: Public integration artifacts do not prove partner-facing delivery, support load, or private integration complexity.
Evidence references: ev-014-integration-extensibility-01, ev-014-integration-extensibility-02, ev-014-integration-extensibility-03, ev-014-integration-extensibility-04, ev-014-integration-extensibility-05

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-014-integration-extensibility-01 | mitchellquinn-workovercv | adapters/status.yml | integration_artifact | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-014-integration-extensibility-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-014-integration-extensibility-03 | mitchellquinn-bounded-monocular-perception | charuco-calibration/config/camera.example.toml | configuration_file | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-014-integration-extensibility-04 | mitchellquinn-claimlint | adapters/status.yml | integration_artifact | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-014-integration-extensibility-05 | mitchellquinn-agent-working-ledger | examples/README.md | integration_artifact | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |

## Engineering Habits

### 1. Externalising context and boundaries

Documentation and design-boundary evidence point to a habit of moving context out of private assumptions and into artifacts that reviewers can inspect.
Supporting signals: sig-001-documentation-reviewer-context, sig-002-architecture-explicit-boundaries
Confidence: high
Caveats: Public documentation does not directly prove workplace team handoff behavior. Repository artifacts show documented boundaries but do not prove how these decisions were negotiated in a team.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-001-documentation-reviewer-context-01 | mitchellquinn-workovercv | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-03 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-04 | mitchellquinn-agent-working-ledger | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-05 | mitchellquinn-skilldoctor | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |

### 2. Building inspectable runnable artifacts

Implementation evidence shows ideas being converted into code surfaces that can be inspected, run, or traced by another technical reader.
Supporting signals: sig-003-implementation-inspectable-runtime
Confidence: high
Caveats: Static source inspection does not prove production runtime reliability or operational ownership.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-003-implementation-inspectable-runtime-01 | mitchellquinn-bounded-monocular-perception | scripts/analyze_brightness_run.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-02 | mitchellquinn-skilldoctor | src/skill_doctor/infer_contract.py | inference_script | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-03 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/train.py | training_script | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-04 | mitchellquinn-claimlint | src/claimlint/classify_claims.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-05 | mitchellquinn-claimlint | src/claimlint/cli.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |

### 3. Validating claims through tests, manifests, metrics, or run records

Validation and measurement evidence shows technical claims being surrounded by checks, benchmark context, manifests, or reproducibility records.
Supporting signals: sig-004-testing-validation-gates, sig-005-evaluation-measurement-artifacts
Confidence: medium
Caveats: Repository tests show public validation behavior, not the full reliability practices used in private or deployed systems. Metric artifacts need domain review before being treated as proof of model or system quality.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-004-testing-validation-gates-01 | mitchellquinn-workovercv | tests/test_analyze.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-02 | mitchellquinn-agent-working-ledger | .github/workflows/ci.yml | CI_workflow | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-03 | mitchellquinn-agent-working-ledger | tests/test_awl_assets.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-04 | mitchellquinn-claimlint | tests/test_claim_extraction.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-05 | mitchellquinn-skilldoctor | tests/test_cli_audit.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |

### 4. Structuring work for modification and review

Project structure, configuration, boundaries, and checks create surfaces for later modification and focused technical review.
Supporting signals: sig-002-architecture-explicit-boundaries, sig-004-testing-validation-gates, sig-006-maintainability-project-structure
Confidence: medium
Caveats: Repository artifacts show documented boundaries but do not prove how these decisions were negotiated in a team. Repository tests show public validation behavior, not the full reliability practices used in private or deployed systems.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-002-architecture-explicit-boundaries-01 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-03 | mitchellquinn-workovercv | schemas/run_manifest.schema.json | configuration_file | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-04 | mitchellquinn-claimlint | docs/architecture.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-05 | mitchellquinn-bounded-monocular-perception | documents/specifications/Live Inference Pipeline - Architecture Sketch v0.3.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |

### 5. Packaging work for technical readers

Packaging and documentation evidence frames the work for readers who need setup context, usage paths, and points to interrogate.
Supporting signals: sig-001-documentation-reviewer-context, sig-008-product-reviewer-positioning, sig-012-technical-communication, sig-014-integration-extensibility
Confidence: medium
Caveats: Public documentation does not directly prove workplace team handoff behavior. Public packaging does not by itself prove user adoption or product-market fit.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-001-documentation-reviewer-context-01 | mitchellquinn-workovercv | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-03 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-04 | mitchellquinn-agent-working-ledger | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-05 | mitchellquinn-skilldoctor | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |

### 6. Automating delivery and platform context

Build, release, platform, or ML operations evidence makes runtime and delivery assumptions available for technical review.
Supporting signals: sig-011-ml-operations-platform, sig-013-build-release-automation
Confidence: high
Caveats: Static repository artifacts do not prove deployed model reliability, monitoring quality, or production ownership. Public build and release artifacts do not prove private release authority, incident response, or production deployment ownership.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-011-ml-operations-platform-01 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/train.py | training_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-02 | mitchellquinn-skilldoctor | src/skill_doctor/infer_contract.py | inference_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-03 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/evaluate.py | evaluation_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-04 | mitchellquinn-workovercv | claimlint/workovercv-20260618-1447Z/run_manifest.json | run_manifest | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-05 | mitchellquinn-workovercv | schemas/run_manifest.schema.json | configuration_file | Selected because it connects model, data, runtime, evaluation, or deployment context. |

### 7. Shaping services and data flows

Service, data-flow, and integration evidence makes system entry points and movement of information easier to inspect.
Supporting signals: sig-010-data-pipeline-engineering, sig-014-integration-extensibility
Confidence: medium
Caveats: Repository data-flow artifacts do not prove data quality, lineage completeness, privacy compliance, or production freshness. Public integration artifacts do not prove partner-facing delivery, support load, or private integration complexity.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-010-data-pipeline-engineering-01 | mitchellquinn-bounded-monocular-perception | 02_synthetic-data-processing-v4.0/rb_pipeline_v4/__init__.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-02 | mitchellquinn-bounded-monocular-perception | failure-analysis/incidents/incident-001-live-distance-regression-spike/evidence/traces/20260518T082303Z__f52e263d-69a4-4c6e-8bac-2606831d0659__e0001d54/mask_background_metadata.json | data_manifest | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-03 | mitchellquinn-claimlint | src/claimlint/ingest_markdown.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-04 | mitchellquinn-skilldoctor | src/skill_doctor/ingest.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-014-integration-extensibility-01 | mitchellquinn-workovercv | adapters/status.yml | integration_artifact | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |

## Problem-Solving Style

The reviewed work suggests a problem-solving style that turns uncertain technical spaces into bounded, inspectable systems. Ambiguity is narrowed through explicit boundaries, runnable implementations, bounded service, platform, or integration surfaces, checks, metrics, or reproducibility records, data, model, or operational workflow traces, and experiment or failure-analysis traces. Where exploratory artifacts are present, the work leaves assumptions, failure modes, or measurement context available for review rather than relying on broad unsupported claims. This supports a research-adjacent engineering profile: exploratory, but biased toward traceability and falsifiable evidence.
Supporting signals: sig-002-architecture-explicit-boundaries, sig-003-implementation-inspectable-runtime, sig-004-testing-validation-gates, sig-005-evaluation-measurement-artifacts, sig-006-maintainability-project-structure, sig-007-research-experimentation-trace, sig-009-test-strategy-automation, sig-010-data-pipeline-engineering, sig-011-ml-operations-platform, sig-014-integration-extensibility
Confidence: medium
Caveats: Static repositories do not show live decision-making, WorkOverCV does not execute notebook artifacts, and public evidence cannot fully show collaboration or operational pressure.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-002-architecture-explicit-boundaries-01 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-03 | mitchellquinn-workovercv | schemas/run_manifest.schema.json | configuration_file | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-04 | mitchellquinn-claimlint | docs/architecture.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-05 | mitchellquinn-bounded-monocular-perception | documents/specifications/Live Inference Pipeline - Architecture Sketch v0.3.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |

## Work Rhythm and Development Cadence

Commit-history evidence and artifact-chronology evidence are interpreted separately. Bounded chronology contains 5 readable public commit record(s) across 5 repository record(s). Dated or staged artifact paths such as 06_live-inference_v0.1/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md, 06_live-inference_v0.2/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md, and 06_live-inference_v0.2/models/distance-orientation/260515-1301_ts-2d-cnn/model_card.md provide artifact-chronology evidence independent of commit count. The visible staged-output modes are staged iteration, release or run curation, failure-analysis progression, and benchmark progression.

Commit-history evidence:
Bounded chronology contains 5 readable public commit record(s) across 5 repository record(s). The public history may represent a curated snapshot rather than the whole work process, so commit cadence should be treated as low-confidence evidence.
Confidence: low
Caveats: Do not equate shallow public history, commit count, or velocity with competence or productivity.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-015-commit-history-signal | mitchellquinn-agent-working-ledger | work_chronology.json | work_chronology | Anchors bounded commit-history interpretation without exposing raw commit subjects or hashes. |

Artifact-chronology evidence:
Dated or staged artifact paths such as 06_live-inference_v0.1/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md, 06_live-inference_v0.2/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md, and 06_live-inference_v0.2/models/distance-orientation/260515-1301_ts-2d-cnn/model_card.md provide artifact-chronology evidence independent of commit count. The visible staged-output modes are staged iteration, release or run curation, failure-analysis progression, and benchmark progression.
Confidence: medium
Caveats: Artifact chronology is inferred from inventory paths and artifact types; it does not show the full private work process.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-016-artifact-chronology-signal-01 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.1/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-017-artifact-chronology-signal-02 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.2/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-018-artifact-chronology-signal-03 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.2/models/distance-orientation/260515-1301_ts-2d-cnn/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-019-artifact-chronology-signal-04 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.3/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-020-artifact-chronology-signal-05 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.3/models/distance-orientation/260515-1301_ts-2d-cnn/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |

Public history limitations: Public repositories may be curated snapshots of a larger work process. Commit counts, commit velocity, and shallow history are not treated as competence or productivity measures.
Confidence: medium
Caveats: Raw commit hashes, commit subjects, and raw timelines remain analysis input only. Dated artifact paths can suggest staged refinement but cannot prove the full work rhythm.

## Environment Fit

May fit well:
- Applied ML, evaluation-heavy, or measurement-oriented teams.
- Research-adjacent engineering or ambiguous technical problem spaces.
- Tool-building contexts that value documentation, boundaries, and inspectability.
- Engineering contexts where runnable artifacts and concrete implementation are important.

May require care:
- Roles where private/company work, live collaboration, or production operation history is essential should probe beyond public repositories.
- Recorded evidence gaps should be handled as interview prompts, not adverse conclusions.

## Role-Family Fit

### 1. Software Engineer

Why discuss: Software-engineering fit is worth discussing when runnable code, explicit interfaces, validation checks, and project structure appear together in the public artifacts. Supporting evidence covers runnable implementation artifacts, system-boundary artifacts, tests or validation gates, maintainability-oriented project structure, and reviewer-facing documentation.
Behaviour fit: The observable match is implementation that is packaged with setup context, bounded interfaces, and checks another engineer can inspect or extend. Evidence basis: runnable implementation artifacts, system-boundary artifacts, tests or validation gates, maintainability-oriented project structure, and reviewer-facing documentation.
Likely contribution: The person would likely contribute inspectable implementation work with clear setup context, bounded interfaces, and reviewable maintenance paths, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for a code walkthrough that covers interfaces, error handling, validation, and maintenance tradeoffs.
- Ask for a walkthrough of one artifact that demonstrates implementation execution.
- Ask for a walkthrough of one artifact that demonstrates system design.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 2. AI Engineer

Why discuss: AI-engineering fit is worth discussing when runnable implementation appears alongside model, data, evaluation, experiment, or validation artifacts. Supporting evidence covers runnable implementation artifacts, measurement and evaluation records, tests or validation gates, system-boundary artifacts, and experiment or failure-analysis traces.
Behaviour fit: The observable match is AI-adjacent engineering that connects executable systems to evaluation context, model or data assumptions, and checks reviewers can inspect. Evidence basis: runnable implementation artifacts, measurement and evaluation records, tests or validation gates, system-boundary artifacts, and experiment or failure-analysis traces.
Likely contribution: The person would likely build inspectable AI-adjacent systems that connect implementation choices to evaluation evidence, data or model assumptions, and validation boundaries, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for a walkthrough of one AI-facing feature or pipeline from input assumptions through implementation, evaluation, and failure limits.
- Ask for a walkthrough of one artifact that demonstrates implementation execution.
- Ask for a walkthrough of one artifact that demonstrates measurement and evaluation.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 3. Applied ML Engineer

Why discuss: Applied-ML fit is worth discussing when model, data, run, or evaluation artifacts make representation choices and measurement context visible. Supporting evidence covers measurement and evaluation records, experiment or failure-analysis traces, runnable implementation artifacts, and reviewer-facing documentation.
Behaviour fit: The observable match is ML-adjacent work that connects implementation to metrics, manifests, model cards, and stated limitations. Evidence basis: measurement and evaluation records, experiment or failure-analysis traces, runnable implementation artifacts, and reviewer-facing documentation.
Likely contribution: The person would likely turn model or data work into reproducible engineering artifacts with measurable claims and reviewer-visible assumptions, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask how one metric, dataset, or model-card claim was chosen, validated, and revised.
- Ask for a walkthrough of one artifact that demonstrates measurement and evaluation.
- Ask for a walkthrough of one artifact that demonstrates experimentation and learning.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 4. Research Engineer

Why discuss: Research-engineering fit is worth discussing when exploratory artifacts preserve assumptions, rejected paths, experiment traces, or bounded technical claims. Supporting evidence covers experiment or failure-analysis traces, measurement and evaluation records, system-boundary artifacts, and reviewer-facing documentation.
Behaviour fit: The observable match is exploratory engineering that turns ambiguity into documented hypotheses, runnable prototypes, and evidence that can be challenged. Evidence basis: experiment or failure-analysis traces, measurement and evaluation records, system-boundary artifacts, and reviewer-facing documentation.
Likely contribution: The person would likely move exploratory technical ideas toward runnable, traceable prototypes without losing evidence boundaries, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for an experiment walkthrough that covers the uncertainty, rejected paths, and evidence that changed direction.
- Ask for a walkthrough of one artifact that demonstrates experimentation and learning.
- Ask for a walkthrough of one artifact that demonstrates measurement and evaluation.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 5. AI Evaluation Engineer

Why discuss: AI-evaluation fit is worth discussing when claims are paired with metrics, checks, reproducibility context, or explicit evidence limits. Supporting evidence covers measurement and evaluation records, tests or validation gates, reviewer-facing documentation, and experiment or failure-analysis traces.
Behaviour fit: The observable match is a claims-auditing style: evidence records, validation gates, and metric context are available for review instead of being left as assertion. Evidence basis: measurement and evaluation records, tests or validation gates, reviewer-facing documentation, and experiment or failure-analysis traces.
Likely contribution: The person would likely make evaluation work auditable by connecting claims to metrics, manifests, checks, and explicit limitations, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for a claims-audit walkthrough that traces an evaluation result back to source evidence and limitations.
- Ask for a walkthrough of one artifact that demonstrates measurement and evaluation.
- Ask for a walkthrough of one artifact that demonstrates validation and reliability.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 6. Developer Tools Engineer

Why discuss: Developer-tools fit is worth discussing when workflows are packaged with command surfaces, adapter contracts, setup documentation, or reviewer context. Supporting evidence covers packaging and usage context, reviewer-facing documentation, runnable implementation artifacts, tests or validation gates, and maintainability-oriented project structure.
Behaviour fit: The observable match is tool-shaped work that exposes installation, invocation, extension points, and failure surfaces for other engineers. Evidence basis: packaging and usage context, reviewer-facing documentation, runnable implementation artifacts, tests or validation gates, and maintainability-oriented project structure.
Likely contribution: The person would likely package technical workflows so other engineers can install, inspect, run, and extend them with less hidden context, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for a tool-user walkthrough that covers setup friction, extension points, and failure modes.
- Ask for a walkthrough of one artifact that demonstrates product packaging.
- Ask for a walkthrough of one artifact that demonstrates documentation and handoff.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 7. Test Automation Engineer

Why discuss: Test-automation fit is worth discussing when tests, CI, fixtures, smoke checks, or strategy notes make verification workflow visible. Supporting evidence covers test automation and strategy records, tests or validation gates, build and release automation records, reviewer-facing documentation, and maintainability-oriented project structure.
Behaviour fit: The observable match is verification work that turns expected behavior, runtime checks, or release gates into repeatable artifacts reviewers can inspect. Evidence basis: test automation and strategy records, tests or validation gates, build and release automation records, reviewer-facing documentation, and maintainability-oriented project structure.
Likely contribution: The person would likely build and maintain reviewable automated checks that clarify expected behavior, test scope, and validation limits, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for a test-strategy walkthrough that covers what is checked, what is deliberately out of scope, and how failures are investigated.
- Ask for a walkthrough of one artifact that demonstrates test strategy and automation.
- Ask for a walkthrough of one artifact that demonstrates validation and reliability.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 8. Data Engineer

Why discuss: Data-engineering fit is worth discussing when ingest, preprocessing, dataset, pipeline, transform, migration, or data manifest artifacts expose data-flow decisions. Supporting evidence covers data pipeline artifacts, measurement and evaluation records, runnable implementation artifacts, maintainability-oriented project structure, and reviewer-facing documentation.
Behaviour fit: The observable match is data-oriented engineering that makes movement, transformation, and assumptions about datasets inspectable. Evidence basis: data pipeline artifacts, measurement and evaluation records, runnable implementation artifacts, maintainability-oriented project structure, and reviewer-facing documentation.
Likely contribution: The person would likely turn data movement and transformation work into reviewable pipeline artifacts with visible assumptions and follow-up questions, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for a data-flow walkthrough from source assumptions through transformation, validation, and downstream use.
- Ask for a walkthrough of one artifact that demonstrates data pipeline engineering.
- Ask for a walkthrough of one artifact that demonstrates measurement and evaluation.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 9. MLOps / ML Platform Engineer

Why discuss: MLOps or ML-platform fit is worth discussing when model, training, inference, evaluation, run, data, or deployment artifacts connect ML work to operational review surfaces. Supporting evidence covers ML operations and platform artifacts, measurement and evaluation records, tests or validation gates, build and release automation records, and reviewer-facing documentation.
Behaviour fit: The observable match is ML-adjacent platform work that links model artifacts, runtime entry points, reproducibility records, and deployment context. Evidence basis: ML operations and platform artifacts, measurement and evaluation records, tests or validation gates, build and release automation records, and reviewer-facing documentation.
Likely contribution: The person would likely make ML workflows more inspectable by connecting model, data, runtime, evaluation, and platform assumptions, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for an ML workflow walkthrough from model or data assumptions through runtime packaging, evaluation, deployment limits, and monitoring expectations.
- Ask for a walkthrough of one artifact that demonstrates mlops and ml platform.
- Ask for a walkthrough of one artifact that demonstrates measurement and evaluation.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 10. Technical Documentation Engineer

Why discuss: Technical-documentation fit is worth discussing when guides, setup notes, architecture docs, tutorials, or handoff artifacts preserve technical context. Supporting evidence covers technical communication artifacts, reviewer-facing documentation, system-boundary artifacts, packaging and usage context, and maintainability-oriented project structure.
Behaviour fit: The observable match is technical communication that helps later readers understand purpose, setup, boundaries, and inspection paths. Evidence basis: technical communication artifacts, reviewer-facing documentation, system-boundary artifacts, packaging and usage context, and maintainability-oriented project structure.
Likely contribution: The person would likely turn implementation and design context into durable technical documentation that supports review, setup, and handoff, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for a documentation walkthrough that explains the intended reader, omitted context, and how the document changed after feedback.
- Ask for a walkthrough of one artifact that demonstrates technical communication.
- Ask for a walkthrough of one artifact that demonstrates documentation and handoff.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 11. Build / Release Engineer

Why discuss: Build or release fit is worth discussing when CI, build configuration, package surfaces, changelog, or release-note artifacts make release workflow visible. Supporting evidence covers build and release automation records, tests or validation gates, maintainability-oriented project structure, and reviewer-facing documentation.
Behaviour fit: The observable match is automation work that exposes build steps, packaging assumptions, release context, or repeatable checks. Evidence basis: build and release automation records, tests or validation gates, maintainability-oriented project structure, and reviewer-facing documentation.
Likely contribution: The person would likely improve build and release workflows by making automation, packaging, and release context inspectable, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for a release walkthrough that covers build inputs, validation gates, versioning decisions, and rollback or failure handling.
- Ask for a walkthrough of one artifact that demonstrates build, release, and automation.
- Ask for a walkthrough of one artifact that demonstrates validation and reliability.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

### 12. Integration / Solutions Engineer

Why discuss: Integration or solutions fit is worth discussing when adapters, plugins, SDKs, clients, examples, or extension artifacts show how other systems connect to the work. Supporting evidence covers integration and extensibility artifacts, packaging and usage context, reviewer-facing documentation, runnable implementation artifacts, and tests or validation gates.
Behaviour fit: The observable match is integration-oriented work that exposes connection points, setup paths, extension behavior, and failure surfaces for other technical users. Evidence basis: integration and extensibility artifacts, packaging and usage context, reviewer-facing documentation, runnable implementation artifacts, and tests or validation gates.
Likely contribution: The person would likely help other systems or developers connect to technical workflows through inspectable adapters, clients, examples, and extension points, subject to the recorded evidence gaps.
Confidence: medium
Caveats: Interpret role-family fit with the recorded evidence gaps in view: gap-001-collaboration_visibility_gap, gap-002-private_and_company_work_visibility_gap, gap-003-development_cadence_visibility_gap.
Interview probes:
- Ask for an integration walkthrough that covers the external assumptions, setup path, extension points, and failure modes.
- Ask for a walkthrough of one artifact that demonstrates integration and extensibility.
- Ask for a walkthrough of one artifact that demonstrates product packaging.
- Ask for an example of reviewed team work, handoff notes, or pull request discussion.
- Ask which private or workplace projects best represent the same working behaviours.

## Evidence Gaps and Follow-Up Questions

### 1. Collaboration Visibility Gap

Observed: Public repository evidence can show documentation and packaging, but it does not directly show team review, pull-request discussion, or workplace collaboration.
Why uncertain: The repository corpus is a public evidence sample and does not expose every work context.
Follow-up: Ask for an example of reviewed team work, handoff notes, or pull request discussion.
Confidence: medium
Scope: collected public repository evidence

### 2. Private And Company Work Visibility Gap

Observed: The reviewed corpus is public repository evidence and may omit private, company, or collaborative work that would materially change interpretation.
Why uncertain: The repository corpus is a public evidence sample and does not expose every work context.
Follow-up: Ask which private or workplace projects best represent the same working behaviours.
Confidence: medium
Scope: collected public repository evidence

### 3. Development Cadence Visibility Gap

Observed: Readable git chronology was unavailable or shallow, so public commit cadence cannot support a confident work-rhythm interpretation.
Why uncertain: The repository corpus is a public evidence sample and does not expose every work context.
Follow-up: Ask the person to walk through a representative project timeline and explain major iteration points.
Confidence: low
Scope: collected public repository evidence

## Confidence and Uncertainty Notes

- Authorship Bounds: Authorship interpretation is bounded to collected public repository evidence and should be verified through discussion when it materially affects interpretation.
- Confidence Summary: Signal confidence distribution: high=9, medium=5, low=0; evidence gaps recorded: 3.
- Cross Repository Consistency: Signals are drawn from 5 repository record(s); cross-repository confidence depends on how many repositories contain matching artifact types.
- Evidence Density: 946 artifact(s) and 14 behaviour signal(s) were selected for analysis.
- Private Work Limitations: Private and company work may be absent from the corpus and should be treated as unknown.
- Public Repository Limitations: GitHub evidence is a sample of public work, not a complete employment history.

## Evidence Appendix

Evidence IDs are included here for audit traceability; human-facing sections use repository/path references.

| Evidence ID | Repository | Path | Artifact type | Why it matters |
| ----------- | ---------- | ---- | ------------- | -------------- |
| ev-001-documentation-reviewer-context-01 | mitchellquinn-workovercv | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-03 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-04 | mitchellquinn-agent-working-ledger | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-001-documentation-reviewer-context-05 | mitchellquinn-skilldoctor | README.md | README | Selected because it exposes reviewer-facing purpose, setup, boundaries, or usage context. |
| ev-002-architecture-explicit-boundaries-01 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-03 | mitchellquinn-workovercv | schemas/run_manifest.schema.json | configuration_file | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-04 | mitchellquinn-claimlint | docs/architecture.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-002-architecture-explicit-boundaries-05 | mitchellquinn-bounded-monocular-perception | documents/specifications/Live Inference Pipeline - Architecture Sketch v0.3.md | architecture_document | Selected because it exposes system boundaries, contracts, architecture, or runtime assumptions. |
| ev-003-implementation-inspectable-runtime-01 | mitchellquinn-bounded-monocular-perception | scripts/analyze_brightness_run.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-02 | mitchellquinn-skilldoctor | src/skill_doctor/infer_contract.py | inference_script | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-03 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/train.py | training_script | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-04 | mitchellquinn-claimlint | src/claimlint/classify_claims.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |
| ev-003-implementation-inspectable-runtime-05 | mitchellquinn-claimlint | src/claimlint/cli.py | source_code | Selected because it provides runnable or inspectable implementation evidence. |
| ev-004-testing-validation-gates-01 | mitchellquinn-workovercv | tests/test_analyze.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-02 | mitchellquinn-agent-working-ledger | .github/workflows/ci.yml | CI_workflow | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-03 | mitchellquinn-agent-working-ledger | tests/test_awl_assets.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-04 | mitchellquinn-claimlint | tests/test_claim_extraction.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-004-testing-validation-gates-05 | mitchellquinn-skilldoctor | tests/test_cli_audit.py | test_file | Selected because it shows repeatable checks around runtime behavior or technical claims. |
| ev-005-evaluation-measurement-artifacts-01 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/evaluate.py | evaluation_script | Selected because it exposes measurement, benchmark, model, data, or run context. |
| ev-005-evaluation-measurement-artifacts-02 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.1/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Selected because it exposes measurement, benchmark, model, data, or run context. |
| ev-005-evaluation-measurement-artifacts-03 | mitchellquinn-workovercv | claimlint/workovercv-20260618-1447Z/run_manifest.json | run_manifest | Selected because it exposes measurement, benchmark, model, data, or run context. |
| ev-006-maintainability-project-structure-01 | mitchellquinn-workovercv | pyproject.toml | configuration_file | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-006-maintainability-project-structure-02 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/config.py | source_code | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-006-maintainability-project-structure-03 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-006-maintainability-project-structure-04 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-006-maintainability-project-structure-05 | mitchellquinn-agent-working-ledger | pyproject.toml | configuration_file | Selected because it helps reviewers inspect project structure, setup, or modification boundaries. |
| ev-008-product-reviewer-positioning-01 | mitchellquinn-workovercv | README.md | README | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-008-product-reviewer-positioning-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-008-product-reviewer-positioning-03 | mitchellquinn-skilldoctor | workflows/skill_audit.yml | configuration_file | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-008-product-reviewer-positioning-04 | mitchellquinn-agent-working-ledger | README.md | README | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-008-product-reviewer-positioning-05 | mitchellquinn-skilldoctor | README.md | README | Selected because it packages the work for technical readers, users, or adapter reviewers. |
| ev-012-technical-communication-01 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-012-technical-communication-02 | mitchellquinn-skilldoctor | docs/architecture.md | architecture_document | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-012-technical-communication-03 | mitchellquinn-claimlint | docs/adapter_contract.md | technical_writeup | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-012-technical-communication-04 | mitchellquinn-agent-working-ledger | docs/anti-patterns.md | technical_writeup | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-012-technical-communication-05 | mitchellquinn-skilldoctor | docs/anti-patterns.md | technical_writeup | Selected because it preserves technical context for setup, handoff, review, or later maintenance. |
| ev-014-integration-extensibility-01 | mitchellquinn-workovercv | adapters/status.yml | integration_artifact | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-014-integration-extensibility-02 | mitchellquinn-workovercv | docs/adapter_contract.md | technical_writeup | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-014-integration-extensibility-03 | mitchellquinn-bounded-monocular-perception | charuco-calibration/config/camera.example.toml | configuration_file | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-014-integration-extensibility-04 | mitchellquinn-claimlint | adapters/status.yml | integration_artifact | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-014-integration-extensibility-05 | mitchellquinn-agent-working-ledger | examples/README.md | integration_artifact | Selected because it exposes adapter, plugin, SDK, client, example, or extension workflow. |
| ev-011-ml-operations-platform-01 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/train.py | training_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-02 | mitchellquinn-skilldoctor | src/skill_doctor/infer_contract.py | inference_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-03 | mitchellquinn-bounded-monocular-perception | 03_rb-training-v2.0/src/evaluate.py | evaluation_script | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-04 | mitchellquinn-workovercv | claimlint/workovercv-20260618-1447Z/run_manifest.json | run_manifest | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-011-ml-operations-platform-05 | mitchellquinn-workovercv | schemas/run_manifest.schema.json | configuration_file | Selected because it connects model, data, runtime, evaluation, or deployment context. |
| ev-013-build-release-automation-01 | mitchellquinn-agent-working-ledger | CHANGELOG.md | release_artifact | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-013-build-release-automation-02 | mitchellquinn-agent-working-ledger | .github/workflows/ci.yml | CI_workflow | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-013-build-release-automation-03 | mitchellquinn-workovercv | schemas/explicit_claim.schema.json | configuration_file | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-013-build-release-automation-04 | mitchellquinn-claimlint | workflows/claim_audit.yml | configuration_file | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-013-build-release-automation-05 | mitchellquinn-skilldoctor | workflows/skill_audit.yml | configuration_file | Selected because it exposes build, release, package, changelog, or automation workflow. |
| ev-010-data-pipeline-engineering-01 | mitchellquinn-bounded-monocular-perception | 02_synthetic-data-processing-v4.0/rb_pipeline_v4/__init__.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-02 | mitchellquinn-bounded-monocular-perception | failure-analysis/incidents/incident-001-live-distance-regression-spike/evidence/traces/20260518T082303Z__f52e263d-69a4-4c6e-8bac-2606831d0659__e0001d54/mask_background_metadata.json | data_manifest | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-03 | mitchellquinn-claimlint | src/claimlint/ingest_markdown.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-010-data-pipeline-engineering-04 | mitchellquinn-skilldoctor | src/skill_doctor/ingest.py | data_pipeline | Selected because it exposes data movement, transformation, manifest, or pipeline assumptions. |
| ev-007-research-experimentation-trace-01 | mitchellquinn-bounded-monocular-perception | failure-analysis/failure-analysis-index.md | failure_analysis | Selected because it preserves experiment, notebook, model-card, or failure-analysis context. |
| ev-007-research-experimentation-trace-02 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.1/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Selected because it preserves experiment, notebook, model-card, or failure-analysis context. |
| ev-009-test-strategy-automation-01 | mitchellquinn-workovercv | tests/test_analyze.py | test_file | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-009-test-strategy-automation-02 | mitchellquinn-agent-working-ledger | .github/workflows/ci.yml | CI_workflow | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-009-test-strategy-automation-03 | mitchellquinn-agent-working-ledger | documents/agent-working-ledger-skill-specification-v0.3.md | technical_writeup | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-009-test-strategy-automation-04 | mitchellquinn-workovercv | schemas/explicit_claim.schema.json | configuration_file | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-009-test-strategy-automation-05 | mitchellquinn-claimlint | tests/test_claim_extraction.py | test_file | Selected because it exposes test automation, CI, smoke, integration, or verification strategy. |
| ev-016-artifact-chronology-signal-01 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.1/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-017-artifact-chronology-signal-02 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.2/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-018-artifact-chronology-signal-03 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.2/models/distance-orientation/260515-1301_ts-2d-cnn/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-019-artifact-chronology-signal-04 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.3/models/distance-orientation/260504-1100_ts-2d-cnn__run_0001/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-020-artifact-chronology-signal-05 | mitchellquinn-bounded-monocular-perception | 06_live-inference_v0.3/models/distance-orientation/260515-1301_ts-2d-cnn/model_card.md | model_card | Shows dated or staged artifact chronology that can be read separately from commit count. |
| ev-015-commit-history-signal | mitchellquinn-agent-working-ledger | work_chronology.json | work_chronology | Anchors bounded commit-history interpretation without exposing raw commit subjects or hashes. |
