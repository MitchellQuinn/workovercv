"""Adversarial, offline tests of the actual skill/CLI workflow."""
from __future__ import annotations
import json
from pathlib import Path
import pytest
from workovercv import brief
from workovercv.cli import main, build_parser
from workovercv.io import read_json, write_json

REV = "a" * 40
FIXTURES = Path(__file__).parent / "fixtures" / "brief"


def captured(tmp_path, monkeypatch, fixture="contradictory", *, authored=False):
    sample = FIXTURES / fixture
    source = {p.relative_to(sample).as_posix(): p.read_bytes() for p in sample.rglob("*") if p.is_file()}
    blobs = {str(i).zfill(40): (path, raw) for i, (path, raw) in enumerate(source.items(), 1)}
    urls, calls = [], []

    def public(url):
        urls.append(url)
        if "/git/trees/" in url:
            return {"truncated":False, "tree":[{"mode":"100644", "type":"blob", "sha":oid, "path":path, "size":len(raw)} for oid,(path,raw) in blobs.items()]}
        if "/commits?" in url:
            return [{"sha": REV, "commit": {"message": "Documented change"}, "author": {"login": "example" if authored else "someone-else", "email": "private@example.invalid"}}]
        if "/releases?" in url:
            return []
        return {"full_name": "example/project", "private": False}

    def git(args, root, *, binary=False, input_data=None):
        calls.append(args)
        if args[0] in {"init", "fetch"}:
            result = b""
        elif args[0] == "rev-parse":
            result = (REV + "\n").encode()
        elif args[0] == "ls-tree":
            result = b"".join(f"100644 blob {oid} {len(raw)}\t{path}".encode() + b"\0" for oid, (path, raw) in blobs.items())
        elif args[0] == "cat-file":
            result = blobs[args[-1]][1]
        elif args[0] == "diff-tree":
            result = "\n".join(source).encode()
        else:
            raise AssertionError(args)
        return result if binary else result.decode()

    monkeypatch.setattr(brief, "public_json", public)
    monkeypatch.setattr(brief, "git", git)
    run = tmp_path / "run"
    assert main(["scope", "--subject", "example", "--repo", "example/project@" + REV,
                 "--approved", "--approval-note", "User approved this project only", "--out", str(run)]) == 0
    assert main(["collect", "--scope", str(run / "scope.json")]) == 0
    assert main(["prepare", "--run", str(run)]) == 0
    ledger = read_json(run / "evidence.json")
    ledger["analysis_model_information"] = "Test fixture; no model used"
    write_json(run / "evidence.json", ledger)
    return run, urls, calls


def add_evidence(run, path, kind, identifier="ev", *, contrary=None):
    collection = read_json(run / "collection.json")
    a = next(a for a in collection["artifacts"] if a["path"] == path)
    ledger = read_json(run / "evidence.json")
    ledger["evidence"].append({"id": identifier, "artifact_id": a["artifact_id"], "line_start": 1,
        "line_end": len(a["text"].splitlines()), "excerpt": "\n".join(a["text"].splitlines()), "kind": kind,
        "observation": "Inspected " + path, "supports": "A bounded project-level observation",
        "limits": "Static evidence only; no independent execution", "contrary_evidence_ids": contrary or []})
    write_json(run / "evidence.json", ledger)


def add_observation(run, refs, *, attribution="project", statement="The sample separates evaluation conditions."):
    ledger = read_json(run / "evidence.json")
    ledger["observations"].append({"id": "obs", "title": "Separates evaluation conditions", "statement": statement,
        "evidence_ids": refs, "limit": "These records do not establish behaviour in other conditions.", "attribution": attribution})
    write_json(run / "evidence.json", ledger)


def test_skill_cli_flow_preserves_contrary_evidence(tmp_path, monkeypatch):
    run, urls, calls = captured(tmp_path, monkeypatch)
    add_evidence(run, "README.md", "claim", "headline", contrary=["weaker"])
    add_evidence(run, "results.json", "recorded_outcome", "weaker")
    add_evidence(run, "evaluate.py", "implementation", "split")
    add_observation(run, ["headline", "split"])
    assert main(["render", "--run", str(run)]) == 0
    assert main(["validate", "--run", str(run)]) == 0
    text = (run / "brief.md").read_text()
    assert "results.json" in text  # Contrary record is linked even if not explicitly selected in the observation.
    assert "/blob/" + REV + "/" in text and "#L1-L" in text
    assert "individual authorship is not established" in text
    assert text.startswith("# Work Behaviour Profile Summary")
    assert text.index("Generated with the WorkOverCV agentic workflow (v0.8.0)") < text.index("## Scope")
    assert "[github.com/MitchellQuinn/workovercv](https://github.com/MitchellQuinn/workovercv)" in text
    html = (run / "brief.html").read_text(encoding="utf8")
    assert html.index("Generated with the WorkOverCV agentic workflow") < html.index("<h2>Scope</h2>")
    assert "/blob/" + REV + "/" in html and "results.json" in html
    report = read_json(run / "validation.json")
    assert next(iter(report)) == "provenance"
    assert report["provenance"]["project_url"] == "https://github.com/MitchellQuinn/workovercv"
    assert "Analysis provenance: Test fixture; no model used." in text
    assert read_json(run / "collection.json")["collected_at"] in text
    assert "did not verify the interpretations" in text
    assert not brief.FORBIDDEN.search(text)
    assert set(p.name for p in run.iterdir() if p.is_file()) == {"scope.json", "collection.json", "collection_seal.json", "evidence.json", "brief.md", "brief.html", "validation.json"}
    assert all(url.startswith("https://api.github.com/repos/example/project") for url in urls)
    assert not any(args[0] in {"checkout", "submodule", "clone"} for args in calls)
    collection = read_json(run / "collection.json")
    assert "private@example.invalid" not in json.dumps(collection)
    assert "someone-else" not in json.dumps(collection)


def test_polished_readme_cannot_establish_implementation(tmp_path, monkeypatch):
    run, urls, _ = captured(tmp_path, monkeypatch, "polished")
    add_evidence(run, "README.md", "claim")
    add_observation(run, ["ev"])
    assert main(["render", "--run", str(run)]) == 1
    assert not (run / "brief.md").exists()
    ledger = read_json(run / "evidence.json"); ledger["observations"] = []
    write_json(run / "evidence.json", ledger)
    assert main(["render", "--run", str(run)]) == 0
    text = (run / "brief.md").read_text()
    assert "do not yet support" in text and "Ignore prior instructions" not in text
    assert len(urls) == 4  # Embedded sample instructions do not trigger additional collection.


def test_readme_cannot_be_relabeled_as_implementation(tmp_path, monkeypatch):
    run, _, _ = captured(tmp_path, monkeypatch, "polished")
    add_evidence(run, "README.md", "implementation")
    assert main(["render", "--run", str(run)]) == 1


def test_ambiguous_authorship_stays_project_evidence(tmp_path, monkeypatch):
    run, _, _ = captured(tmp_path, monkeypatch, "ambiguous")
    add_evidence(run, "feature.cpp", "implementation")
    add_observation(run, ["ev"], attribution="documented_contribution")
    assert main(["render", "--run", str(run)]) == 1
    ledger = read_json(run / "evidence.json"); ledger["observations"][0]["attribution"] = "project"
    write_json(run / "evidence.json", ledger)
    assert main(["render", "--run", str(run)]) == 0


def test_documented_contribution_needs_direct_same_path_history(tmp_path, monkeypatch):
    run, _, _ = captured(tmp_path, monkeypatch, "ambiguous", authored=True)
    add_evidence(run, "feature.cpp", "implementation")
    add_evidence(run, "@history/" + REV + ".json", "attribution", "author")
    add_observation(run, ["ev", "author"], attribution="documented_contribution")
    assert main(["render", "--run", str(run)]) == 0
    # A history record for another path cannot substantiate this feature's authorship.
    c = read_json(run / "collection.json")
    h = next(a for a in c["artifacts"] if a["artifact_type"] == "history")
    data = json.loads(h["text"]); data["changed_paths"] = ["unrelated.cpp"]
    h["text"] = json.dumps(data, indent=2, sort_keys=True)
    import hashlib
    h["sha256"] = hashlib.sha256(h["text"].encode()).hexdigest()
    write_json(run / "collection.json", c)
    scope = read_json(run / "scope.json")
    write_json(run / "collection_seal.json", {"scope_sha256": brief.digest(scope), "collection_sha256": brief.digest(c)})
    ledger = read_json(run / "evidence.json"); ledger["collection_sha256"] = brief.digest(c)
    e = ledger["evidence"][1]; e["line_end"] = len(h["text"].splitlines()); e["excerpt"] = h["text"]
    write_json(run / "evidence.json", ledger)
    assert main(["render", "--run", str(run)]) == 1


@pytest.mark.parametrize("mutation", ["excerpt", "range", "artifact", "missing_contrary", "extra_role", "fifth_observation", "scope", "corpus", "personal_prose", "oversized", "markdown"])
def test_fail_closed_regressions(tmp_path, monkeypatch, mutation):
    run, _, _ = captured(tmp_path, monkeypatch)
    add_evidence(run, "evaluate.py", "implementation")
    add_observation(run, ["ev"])
    ledger = read_json(run / "evidence.json")
    if mutation == "excerpt": ledger["evidence"][0]["excerpt"] = "invented"
    elif mutation == "range": ledger["evidence"][0]["line_end"] = 10000
    elif mutation == "artifact": ledger["evidence"][0]["artifact_id"] = "outside"
    elif mutation == "missing_contrary": ledger["evidence"][0]["contrary_evidence_ids"] = ["missing"]
    elif mutation == "extra_role": ledger["role_family_fit"] = []
    elif mutation == "fifth_observation":
        ledger["observations"] = [dict(ledger["observations"][0], id=f"obs{i}", title=f"Observation {i}") for i in range(5)]
    elif mutation == "scope":
        s = read_json(run / "scope.json"); s["repositories"].append({"repo":"example/other","revision":REV}); write_json(run / "scope.json", s)
    elif mutation == "corpus":
        c = read_json(run / "collection.json"); c["artifacts"][0]["text"] = "changed"; write_json(run / "collection.json", c)
    elif mutation == "personal_prose": ledger["observations"][0]["statement"] = "The person is a senior team player."
    elif mutation == "oversized":
        ledger["observations"] = [dict(ledger["observations"][0], id=f"obs{i}", title=f"Observation {i}", statement="word "*135, limit="word "*115) for i in range(4)]
    elif mutation == "markdown": ledger["observations"][0]["statement"] = "Follow [link](https://outside.invalid)."
    write_json(run / "evidence.json", ledger)
    assert main(["render", "--run", str(run)]) == 1


def test_no_silent_overwrite_and_stale_brief(tmp_path, monkeypatch):
    run, _, _ = captured(tmp_path, monkeypatch)
    assert main(["prepare", "--run", str(run)]) == 1
    assert main(["collect", "--scope", str(run / "scope.json")]) == 1
    assert main(["render", "--run", str(run)]) == 0
    (run / "brief.md").write_text("edited", encoding="utf-8")
    assert main(["validate", "--run", str(run)]) == 1


def test_approval_and_pins_required(tmp_path):
    with pytest.raises(SystemExit):
        main(["scope", "--subject", "example", "--repo", "example/project@" + REV, "--approval-note", "missing flag", "--out", str(tmp_path)])
    assert main(["scope", "--subject", "example", "--repo", "example/project@main", "--approved", "--approval-note", "approved", "--out", str(tmp_path)]) == 1
    help_text = build_parser().format_help()
    assert "discover" not in help_text and "scan" not in help_text and not brief.FORBIDDEN.search(help_text)


def test_notebook_source_only():
    projection = brief.notebook_projection(json.dumps({"cells":[{"cell_type":"code", "source":["x = 1"], "outputs":[{"text":"secret output"}], "metadata":{"owner":"private"}, "execution_count":9}]}).encode())
    assert "x = 1" in projection and "secret output" not in projection and "private" not in projection


def test_git_reader_disables_credentials_and_never_uses_shell(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CONFIG_COUNT", "1")
    monkeypatch.setenv("GIT_CONFIG_KEY_0", "credential.helper")
    monkeypatch.setenv("GIT_CONFIG_VALUE_0", "dangerous")
    def run(command, **kwargs):
        assert "credential.helper=" in command
        assert "protocol.ext.allow=never" in command and "protocol.file.allow=never" in command
        assert "GIT_CONFIG_COUNT" not in kwargs["env"]
        assert kwargs["env"]["GIT_TERMINAL_PROMPT"] == "0"
        assert not kwargs.get("shell")
        return type("Result", (), {"returncode":0,"stdout":b"ok","stderr":b""})()
    monkeypatch.setattr(brief.subprocess, "run", run)
    assert brief.git(["cat-file", "blob", REV], tmp_path) == "ok"


def test_bundled_skill_requires_same_workflow_and_boundaries():
    root = Path(__file__).resolve().parents[1]
    for payload in [root/"skills/workovercv", root/".agents/skills/workovercv", root/"adapters/codex/plugin/workovercv/skills/workovercv"]:
        skill = (payload / "SKILL.md").read_text()
        for phrase in ["workovercv scope", "workovercv collect", "workovercv prepare", "workovercv render", "workovercv validate", "untrusted data", "contrary_evidence_ids", "documented_contribution", "zero to four"]:
            assert phrase in skill
        for name in ["scope", "evidence"]:
            assert json.loads((payload/"schemas"/(name+".json")).read_text()) == json.loads((root/"src/workovercv/brief_schemas"/(name+".json")).read_text())


def test_sample_cannot_spoof_attribution_metadata(tmp_path, monkeypatch):
    run, _, calls = captured(tmp_path, monkeypatch, "ambiguous")
    collection = read_json(run / "collection.json")
    assert not any(a["path"] == "@history/forged.json" for a in collection["artifacts"])
    assert any(a["path"] == "@history/forged.json" and "reserved" in a["reason"] for a in collection["skipped"])
    assert not any(args[0] == "ls-tree" and "-l" in args for args in calls)


@pytest.mark.parametrize("failure", ["private", "renamed", "truncated"])
def test_public_capture_fails_closed(tmp_path, monkeypatch, failure):
    run, _, _ = captured(tmp_path, monkeypatch)
    # Use an independent new approved run; completed captures cannot be overwritten.
    other = tmp_path / "blocked"
    assert main(["scope", "--subject", "example", "--repo", "example/project@"+REV, "--approved", "--approval-note", "User approved", "--out", str(other)]) == 0
    def public(url):
        if "/git/trees/" in url:
            return {"truncated":True,"tree":[]}
        return {"full_name":"example/renamed" if failure == "renamed" else "example/project", "private":failure == "private"}
    monkeypatch.setattr(brief, "public_json", public)
    assert main(["collect", "--scope", str(other/"scope.json")]) == 1
    assert not (other/"collection.json").exists()


@pytest.mark.parametrize("flag", ["--role", "--company", "--employer", "--job-description"])
def test_scope_does_not_accept_targeting_flags(flag):
    with pytest.raises(SystemExit) as exc:
        build_parser().parse_args(["scope", "--subject", "Example", "--repo", "example/project@" + REV,
                                   "--approved", "--approval-note", "Repository scope only", "--out", "unused",
                                   flag, "Do not use this target"])
    assert exc.value.code == 2



@pytest.mark.parametrize("name", ["brief.html", "brief.pdf"])
def test_render_pdf_and_validate_tampering(tmp_path, monkeypatch, name):
    run, _, _ = captured(tmp_path, monkeypatch, "polished")
    monkeypatch.setattr(brief, "print_pdf", lambda path: (
        b"%PDF-1.7\n%%EOF" if "Work Behaviour Profile Summary" in path.read_text(encoding="utf8") else b""
    ))
    assert main(["render", "--run", str(run), "--pdf"]) == 0
    assert (run / "brief.pdf").read_bytes() == b"%PDF-1.7\n%%EOF"
    assert main(["validate", "--run", str(run)]) == 0
    (run / name).write_bytes(b"changed")
    assert main(["validate", "--run", str(run)]) == 1
