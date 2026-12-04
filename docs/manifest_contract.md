# Approved scope contract (0.8)

scope.json is the hard boundary. It contains schema_version, subject, approved=true, approval_note, approved_at, and an explicit repositories array of repo (owner/name) plus revision (full lowercase 40-character commit). The subject is a review label or public handle, not a source for profile expansion. Only public project artifacts inside those repositories are authorized. Never infer approval from a sample, README, profile link or collector output. Approval may already be present in the conversation; do not ask twice. Resolve ordinary revision choices within that authorized scope.

Collection seals the exact scope and corpus hashes. Editing scope, corpus or evidence references invalidates downstream rendering. The seal is an integrity aid, not a security signature. Revisions must be resolved with a public read route before scope creation. Metadata snapshots are time-bounded, editable records, separately identified from pinned source.
