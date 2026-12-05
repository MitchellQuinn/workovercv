# Work Behaviour Profile Summary

## Mitchell Quinn

Evidence snapshot captured 4 December 2026 · Report generated 5 December 2026

Generated with the WorkOverCV agentic workflow (v0.8.0), available at:

[github.com/MitchellQuinn/workovercv](https://github.com/MitchellQuinn/workovercv)

---

## Scope

[industrial-sound-anomaly-detection](https://github.com/MitchellQuinn/industrial-sound-anomaly-detection/tree/917bb394fc34de35e117fd61c808086d9416e935) · [vc-weight-sorter-cell](https://github.com/MitchellQuinn/vc-weight-sorter-cell/tree/352ee5633ffdd60f9a41f3fe49b5be77303e34bb) · [bounded-monocular-perception](https://github.com/MitchellQuinn/bounded-monocular-perception/tree/9e7ce1ebda425635981b12fe117865cdc618cd2d)

Static public snapshots; no sample code executed. Unless linked to a specific contribution, observations describe the project; individual authorship is not established. The samples do not establish day-to-day collaboration. An AI-assisted review recorded observations and their limits in an evidence ledger. WorkOverCV checked cited excerpts against the pinned public snapshots. Those checks did not verify the interpretations.

## Executive Work Profile

Across these projects, the record shows a pattern: test where reported performance might break down, keep simulation results separate from live acceptance, and link a proposed fix to the evidence behind it. The examples below show both the work and where the evidence stops.

## Observed Work Behaviours

### Tests beyond the headline evaluation boundary

The sound project records 94.79% clip accuracy under random clip splitting, versus 64.71% and 61.86% with unit 02 held out. The write-up explicitly treats the drop as informative and asks whether the model generalises across machine identity.

**Evidence:** [Random split](https://github.com/MitchellQuinn/industrial-sound-anomaly-detection/blob/917bb394fc34de35e117fd61c808086d9416e935/models/20260322-1335-2d_sound_v0.7/metrics.json#L1-L34) · [16-epoch holdout](https://github.com/MitchellQuinn/industrial-sound-anomaly-detection/blob/917bb394fc34de35e117fd61c808086d9416e935/models/20260322-1438-2d_sound_v0.8/model_card.md#L25-L57) · [4-epoch holdout](https://github.com/MitchellQuinn/industrial-sound-anomaly-detection/blob/917bb394fc34de35e117fd61c808086d9416e935/models/20260323-1659-2d_sound_v0.8/model_card.md#L25-L57) · [Split configuration](https://github.com/MitchellQuinn/industrial-sound-anomaly-detection/blob/917bb394fc34de35e117fd61c808086d9416e935/train/2d-cnn/notebooks/2d_sound_v0.8.ipynb) · [Technical write-up](https://github.com/MitchellQuinn/industrial-sound-anomaly-detection/blob/917bb394fc34de35e117fd61c808086d9416e935/documents/technical-writeup-industrial-sound-anomaly-detection.md#L168-L189) · [Run manifest](https://github.com/MitchellQuinn/industrial-sound-anomaly-detection/blob/917bb394fc34de35e117fd61c808086d9416e935/models/20260322-1438-2d_sound_v0.8/run_manifest.json#L1-L56)

**Limit:** These are saved results, not reruns. Exact splits and checkpoints are excluded, manifests record dirty working trees, and one held-out unit with differing run lengths does not establish broad generalisation.

### Keeps simulation checks separate from live acceptance

The sorter implements stale-command/rearm test cases and publishes a package record of 217 managed passes. It separately records historical live FAT as 12 of 16 cases passed, preserving blocked, pending and partial work. This supports discussion of specific failure and recovery conditions.

**Evidence:** [Recovery tests](https://github.com/MitchellQuinn/vc-weight-sorter-cell/blob/352ee5633ffdd60f9a41f3fe49b5be77303e34bb/unity/tests/VirtualCommissioning.ParcelSorter.Tests/StaleAndRecoveryTests.cs#L8-L54) · [Package validation](https://github.com/MitchellQuinn/vc-weight-sorter-cell/blob/352ee5633ffdd60f9a41f3fe49b5be77303e34bb/docs/package-validation.json#L24-L52) · [Excluded live checks](https://github.com/MitchellQuinn/vc-weight-sorter-cell/blob/352ee5633ffdd60f9a41f3fe49b5be77303e34bb/docs/package-validation.json#L69-L82) · [Live FAT record](https://github.com/MitchellQuinn/vc-weight-sorter-cell/blob/352ee5633ffdd60f9a41f3fe49b5be77303e34bb/docs/Validation.md#L3-L17)

**Limit:** The public records are derived summaries; raw machine/session logs were not inspected. Managed tests and passive startup do not establish live commissioning, and separate HMI acceptance remains incomplete.

### Connects a failure hypothesis to a corrective mechanism

The perception investigation compares live distance bias with synthetic/live apparent scale, documents a parameterised rescaling profile, and includes tests of independent width/height correction. It keeps the reported follow-up error and residual close-range bias visible.

**Evidence:** [Incident report](https://github.com/MitchellQuinn/bounded-monocular-perception/blob/9e7ce1ebda425635981b12fe117865cdc618cd2d/failure-analysis/incidents/incident-005-live-synthetic-apparent-scale-mismatch/live-synthetic-apparent-scale-mismatch-report.md#L9-L19) · [Correction profile](https://github.com/MitchellQuinn/bounded-monocular-perception/blob/9e7ce1ebda425635981b12fe117865cdc618cd2d/06_live-inference_v0.3/config/model_representation_transform_arducam_ar0234_incident005.toml#L6-L28) · [Rescaling tests](https://github.com/MitchellQuinn/bounded-monocular-perception/blob/9e7ce1ebda425635981b12fe117865cdc618cd2d/06_live-inference_v0.3/tests/test_model_representation_transform.py#L60-L89) · [Follow-up evidence](https://github.com/MitchellQuinn/bounded-monocular-perception/blob/9e7ce1ebda425635981b12fe117865cdc618cd2d/failure-analysis/incidents/incident-005-live-synthetic-apparent-scale-mismatch/evidence/evidence-manifest.md#L30-L50)

**Limit:** The latest 0.080 m MAE is a small reported sweep with -0.145 m close-range bias. Raw follow-up traces/CSV are absent from the public evidence; this does not establish complete remediation or isolate the transform effect.

## Questions to Discuss

- Which parts of these implementations, experiment decisions and public records were yours, and what changed after another person reviewed them?
- What independent evidence would establish unseen-unit performance, completed live PLC/HMI acceptance and the perception correction outside the reported samples?

Snapshot: 2026-12-04T17:42:13Z. Analysis provenance: Codex agent review; precise model identifier not disclosed by the runtime.
