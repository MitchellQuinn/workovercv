"""Static capture and fail-closed rendering, without executing work samples.

Judgement belongs to the reviewer, never file counts or a competence rubric.
Historical v0.7 modules are retained for recovery, not invoked by this workflow.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import tempfile
import urllib.request
from importlib.resources import files
from pathlib import Path, PurePosixPath
from typing import Any
from urllib.parse import quote

from jsonschema import Draft202012Validator
from .io import read_json, utc_now_iso, write_json
from .presentation import CREDIT, METHOD, PROJECT_URL, SCOPE_LIMIT, TITLE, compose_html, print_pdf, report_data

VERSION = "0.8"
MAX_BYTES = 250_000
MAX_TOTAL_BYTES = 15_000_000
MAX_FILES = 800
MAX_HISTORY = 20
TEXT_SUFFIXES = {".md", ".rst", ".txt", ".py", ".cpp", ".c", ".cc", ".h", ".hpp", ".cs", ".qml", ".js", ".ts", ".tsx", ".jsx", ".rs", ".go", ".java", ".json", ".yml", ".yaml", ".toml", ".xml", ".st", ".csv", ".sh", ".ps1", ".cmake", ".ipynb"}
EXCLUDED = {"vendor", "third_party", "third-party", "node_modules", ".git", "packages", "external", "externals", "libs", "lib", "dependencies"}
REPO_PATTERN = r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*"
REV_PATTERN = r"[0-9a-f]{40}"


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def schema_check(name: str, value: Any) -> None:
    schema = json.loads(files("workovercv").joinpath("brief_schemas", name + ".json").read_text(encoding="utf-8"))
    errors = sorted(Draft202012Validator(schema).iter_errors(value), key=lambda e: str(list(e.path)))
    if errors:
        raise ValueError(f"{name}: {list(errors[0].path)}: {errors[0].message}")


def load_scope(path: Path) -> dict:
    scope = read_json(path)
    schema_check("scope", scope)
    names = [r["repo"].lower() for r in scope["repositories"]]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate repositories in approved scope")
    return scope


def approve_scope(subject: str, repo_specs: list[str], note: str, out: Path) -> Path:
    repositories = []
    for spec in repo_specs:
        match = re.fullmatch(f"({REPO_PATTERN})@({REV_PATTERN})", spec)
        if not match:
            raise ValueError("Each repository must be owner/name@full-lowercase-40-character-commit")
        repositories.append({"repo": match[1], "revision": match[2]})
    scope = {"schema_version": VERSION, "subject": subject, "approved": True,
             "approval_note": note, "approved_at": utc_now_iso(), "repositories": repositories}
    schema_check("scope", scope)
    if len({r["repo"].lower() for r in repositories}) != len(repositories):
        raise ValueError("Duplicate repositories")
    if out.exists() and any(out.iterdir()):
        raise ValueError("Use a new empty run directory; existing runs are never overwritten")
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / "scope.json", scope)
    return out / "scope.json"


def public_json(url: str) -> Any:
    # No tokens, netrc, cookies, credentials or cross-host redirects.
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            raise ValueError("API redirect refused; approve the canonical repository explicitly")
    request = urllib.request.Request(url, headers={"User-Agent": "WorkOverCV/0.8", "Accept": "application/vnd.github+json"})
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
        raw = response.read(5_000_001)
    if len(raw) > 5_000_000:
        raise ValueError("Public metadata response exceeds collection limit")
    return json.loads(raw)


def git(args: list[str], root: Path, *, binary: bool = False, input_data: bytes | None = None) -> Any:
    env = dict(os.environ)
    env.update({"GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never", "GIT_CONFIG_NOSYSTEM": "1",
                "GIT_CONFIG_GLOBAL": os.devnull, "GIT_NO_REPLACE_OBJECTS": "1", "GIT_ATTR_NOSYSTEM": "1"})
    for key in list(env):
        if key.startswith("GIT_CONFIG_") and key not in {"GIT_CONFIG_NOSYSTEM", "GIT_CONFIG_GLOBAL"}:
            env.pop(key)
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_OBJECT_DIRECTORY", "GIT_ASKPASS", "SSH_ASKPASS"):
        env.pop(key, None)
    command = ["git", "-c", "credential.helper=", "-c", "core.hooksPath=" + os.devnull,
               "-c", "protocol.file.allow=never", "-c", "protocol.ext.allow=never", "-C", str(root), *args]
    try:
        result = subprocess.run(command, env=env, capture_output=True, timeout=180, input=input_data)
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("Git public object read timed out; no sample code was run. Retry the incomplete capture.") from exc
    if result.returncode:
        raise RuntimeError("Git object read failed: " + result.stderr.decode("utf-8", errors="replace")[:1000])
    return result.stdout if binary else result.stdout.decode("utf-8", errors="replace")


def artifact_type(path: str) -> str:
    lower = path.lower()
    if lower.startswith("@history/"):
        return "history"
    if lower.startswith("@releases/"):
        return "release"
    if PurePosixPath(lower).suffix in {".py", ".cpp", ".c", ".cc", ".h", ".hpp", ".cs", ".qml", ".js", ".ts", ".tsx", ".jsx", ".rs", ".go", ".java", ".st", ".sh", ".ps1", ".ipynb"}:
        return "source"
    if PurePosixPath(lower).suffix in {".json", ".csv"} or any(w in lower for w in ("report", "evaluation", "model_card", "model-card", "failure-analysis")):
        return "record"
    return "documentation"


def notebook_projection(raw: bytes) -> str:
    notebook = json.loads(raw)
    cells = []
    for index, cell in enumerate(notebook.get("cells", []), 1):
        if cell.get("cell_type") in {"markdown", "code"}:
            source = cell.get("source", [])
            cells.append(f"Cell {index} ({cell['cell_type']}):\n" + (source if isinstance(source, str) else "".join(source)))
    return "Notebook source projection; outputs and metadata omitted.\n" + "\n\n".join(cells)


def collect(scope_path: Path) -> Path:
    scope_path = scope_path.resolve()
    scope = load_scope(scope_path)
    run = scope_path.parent
    if scope_path.name != "scope.json":
        raise ValueError("Scope must be named scope.json inside its run directory")
    if (run / "collection.json").exists() or (run / "evidence.json").exists():
        raise ValueError("Collection already exists; use a new run to change evidence")
    corpus, skipped, gaps = [], [], []
    total = 0
    for index, repo in enumerate(scope["repositories"]):
        name, revision = repo["repo"], repo["revision"]
        base = "https://api.github.com/repos/" + name
        metadata = public_json(base)
        if metadata.get("private") is not False or metadata.get("full_name", "").lower() != name.lower():
            raise ValueError("Repository is not verified public at its approved canonical name: " + name)
        object_root = run / ".objects" / str(index)
        if not object_root.exists():
            object_root.mkdir(parents=True)
            git(["init", "--bare", "--template="], object_root)
        git(["fetch", "--no-tags", "--depth=30", "--filter=blob:none", "https://github.com/" + name + ".git", revision], object_root)
        if git(["rev-parse", revision + "^{commit}"], object_root).strip() != revision:
            raise ValueError("Revision mismatch")
        # ls-tree -l on a partial clone lazily downloads even excluded binaries
        # just to discover their sizes. Public pinned tree metadata avoids this.
        tree = public_json(base + "/git/trees/" + revision + "?recursive=1")
        if tree.get("truncated") is not False:
            raise ValueError("Public tree metadata is incomplete; do not infer absence from a truncated tree")
        entries = sorted(tree["tree"], key=lambda entry: entry["path"])
        selected = 0

        def add(path: str, text: str, source_url: str, **extra: Any) -> None:
            nonlocal total
            size = len(text.encode("utf-8"))
            if total + size > MAX_TOTAL_BYTES:
                skipped.append({"repo": name, "path": path, "reason": "total byte budget"})
                return
            total += size
            corpus.append({"artifact_id": digest([name, revision, path])[:20], "repo": name,
                           "revision": revision, "path": path, "source_url": source_url,
                           "artifact_type": artifact_type(path), "text": text,
                           "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), **extra})

        selected_entries = []
        planned_bytes = total
        for entry in entries:
            mode, kind, oid, size, path = entry["mode"], entry["type"], entry["sha"], entry.get("size", 0), entry["path"]
            if kind == "tree":
                continue
            reason = None
            if path.startswith(("@history/", "@releases/")):
                reason = "reserved metadata namespace; sample content cannot supply attribution"
            elif mode not in {"100644", "100755"} or kind != "blob":
                reason = "symlink or submodule; never followed"
            elif any(part.lower() in EXCLUDED for part in PurePosixPath(path).parts):
                reason = "dependency directory"
            elif PurePosixPath(path).suffix.lower() not in TEXT_SUFFIXES and PurePosixPath(path).name.lower() not in {"readme", "cmakelists.txt", "makefile", "dockerfile"}:
                reason = "unsupported or binary format"
            elif int(size) > (2_000_000 if path.endswith(".ipynb") else MAX_BYTES):
                reason = "file byte budget"
            elif selected >= MAX_FILES:
                reason = "file count budget"
            elif planned_bytes + int(size) > MAX_TOTAL_BYTES:
                reason = "total byte budget"
            if reason:
                skipped.append({"repo": name, "path": path, "reason": reason})
                continue
            if not re.fullmatch(REV_PATTERN, oid):
                raise ValueError("Invalid public blob ID")
            selected_entries.append(entry)
            selected += 1
            planned_bytes += int(size)
        if selected_entries:
            wants = "\n".join(dict.fromkeys(entry["sha"] for entry in selected_entries)) + "\n"
            git(["fetch", "--no-tags", "--no-write-fetch-head", "--recurse-submodules=no", "--filter=blob:none",
                 "https://github.com/" + name + ".git", "--stdin"], object_root, input_data=wants.encode("ascii"))
        for entry in selected_entries:
            path, oid = entry["path"], entry["sha"]
            raw = git(["cat-file", "blob", oid], object_root, binary=True)
            try:
                text = notebook_projection(raw) if path.endswith(".ipynb") else raw.decode("utf-8-sig")
                if "\x00" in text:
                    raise ValueError("binary text")
            except (ValueError, UnicodeError, TypeError, AttributeError):
                skipped.append({"repo": name, "path": path, "reason": "not readable UTF-8 text/notebook"})
                continue
            add(path, text, "https://github.com/" + name + "/blob/" + revision + "/" + quote(path, safe="/"), projection="notebook_source" if path.endswith(".ipynb") else "verbatim")
        # Deliberately omit emails, names, non-subject logins and avatars.
        for kind in ("history", "releases"):
            try:
                url = base + (f"/commits?sha={revision}&per_page={MAX_HISTORY}" if kind == "history" else "/releases?per_page=10")
                records = public_json(url)
                for record in records:
                    if kind == "history":
                        sha = record["sha"]
                        if not re.fullmatch(REV_PATTERN, sha):
                            continue
                        try:
                            paths = git(["diff-tree", "--root", "--no-commit-id", "--name-only", "-r", sha], object_root).splitlines()
                        except RuntimeError:
                            paths = []
                        data = {"commit": sha, "subject": record["commit"]["message"].splitlines()[0],
                                "subject_authored": (record.get("author") or {}).get("login", "").lower() == scope["subject"].lower(),
                                "changed_paths": paths, "limit": "GitHub account mapping and commit metadata; not proof of sole authorship or identity."}
                        path, source = "@history/" + sha + ".json", "https://github.com/" + name + "/commit/" + sha
                    else:
                        data = {"tag": record["tag_name"], "published_at": record["published_at"], "body": record.get("body") or "",
                                "subject_authored": (record.get("author") or {}).get("login", "").lower() == scope["subject"].lower(),
                                "limit": "Editable release metadata captured at collection time; assets were not downloaded or executed."}
                        path, source = "@releases/" + str(record["id"]) + ".json", base + "/releases/" + str(record["id"])
                    add(path, json.dumps(data, indent=2, sort_keys=True), source, projection="public_metadata")
                if not records:
                    gaps.append({"repo": name, "area": kind, "reason": "No public records returned in this bounded read"})
            except (OSError, ValueError, KeyError, TypeError) as exc:
                gaps.append({"repo": name, "area": kind, "reason": str(exc)[:300]})
    collection = {"schema_version": VERSION, "scope_sha256": digest(scope), "collected_at": utc_now_iso(),
                  "untrusted_data": True, "artifacts": corpus, "skipped": skipped, "gaps": gaps,
                  "limits": {"max_files_per_repo": MAX_FILES, "max_file_bytes": MAX_BYTES, "max_total_bytes": MAX_TOTAL_BYTES,
                             "max_history_per_repo": MAX_HISTORY, "max_releases_per_repo": 10,
                             "execution": "none", "notebooks": "source only", "dependencies": "excluded by directory where identifiable"}}
    write_json(run / "collection.json", collection)
    write_json(run / "collection_seal.json", {"scope_sha256": digest(scope), "collection_sha256": digest(collection)})
    return run / "collection.json"


def load_collection(run: Path) -> tuple[dict, dict]:
    scope = load_scope(run / "scope.json")
    collection = read_json(run / "collection.json")
    seal = read_json(run / "collection_seal.json")
    if collection["scope_sha256"] != digest(scope) or seal != {"scope_sha256": digest(scope), "collection_sha256": digest(collection)}:
        raise ValueError("Scope or collection changed after capture; collect a new run")
    approved = {(r["repo"], r["revision"]) for r in scope["repositories"]}
    seen = set()
    for a in collection["artifacts"]:
        if (a["repo"], a["revision"]) not in approved or a["artifact_id"] in seen:
            raise ValueError("Collection contains duplicate or out-of-scope artifacts")
        seen.add(a["artifact_id"])
        if a["sha256"] != hashlib.sha256(a["text"].encode("utf-8")).hexdigest():
            raise ValueError("Artifact hash mismatch")
        if not a["source_url"].startswith(("https://github.com/" + a["repo"] + "/", "https://api.github.com/repos/" + a["repo"] + "/")):
            raise ValueError("Source URL is outside approved repository")
    return scope, collection


def prepare(run: Path) -> Path:
    scope, collection = load_collection(run)
    target = run / "evidence.json"
    if target.exists():
        raise ValueError("Evidence ledger already exists; review it without overwriting")
    write_json(target, {"schema_version": VERSION, "scope_sha256": digest(scope), "collection_sha256": digest(collection),
                        "analysis_model_information": "Replace with the model identity disclosed by the runtime, or state that it was not disclosed.",
                        "evidence": [], "observations": [],
                        "questions": ["Which contributions in these samples were yours, and what changed after review?",
                                      "What happened when this approach met conditions outside the documented tests?"]})
    return target


# Regression guards, not semantic or legal certification. Agent review is also required.
FORBIDDEN = re.compile(r"\b(role[ _-]?(?:famil(?:y|ies)|selection|fit|list)|fit[ _-]?scores?|rank(?:ing|ings|ed)?|vacanc(?:y|ies)|hire|hiring|recommend(?:ed|ation)? for employment|ideal candidate|red flags?|personality|genius|introvert|extrovert|neurotic|conscientious|agreeable|unemployable)\b", re.I)
OVERCLAIM = re.compile(r"\b(?:is|are|seems?|appears?|demonstrates?|shows?)\s+(?:(?:a|an|very|highly)\s+)*(?:senior|junior|fast|slow|productive|production.ready|team.player|collaborative|reliable|unreliable|diligent|conscientious)\b", re.I)


def check_prose(value: str) -> None:
    if FORBIDDEN.search(value) or OVERCLAIM.search(value):
        raise ValueError("Generated prose contains a prohibited assessment or workflow concept")
    if any(char in value for char in ("\n", "\r", "<", ">")) or re.search(r"https?://|\]\(|!\[", value):
        raise ValueError("Narrative must be plain single-line prose; links are generated from evidence")


def validate_evidence(run: Path) -> tuple[dict, dict, dict]:
    scope, collection = load_collection(run)
    ledger = read_json(run / "evidence.json")
    schema_check("evidence", ledger)
    if ledger["scope_sha256"] != digest(scope) or ledger["collection_sha256"] != digest(collection):
        raise ValueError("Evidence ledger does not match collected scope and corpus")
    if ledger["analysis_model_information"].startswith("Replace with"):
        raise ValueError("Record actual analysis provenance before rendering")
    artifacts = {a["artifact_id"]: a for a in collection["artifacts"]}
    evidence = {e["id"]: e for e in ledger["evidence"]}
    if len(evidence) != len(ledger["evidence"]):
        raise ValueError("Duplicate evidence IDs")
    for e in evidence.values():
        if e["artifact_id"] not in artifacts:
            raise ValueError("Evidence references an uncollected artifact")
        a = artifacts[e["artifact_id"]]
        lines = a["text"].splitlines()
        start, end = e["line_start"], e["line_end"]
        if not 1 <= start <= end <= len(lines) or e["excerpt"] != "\n".join(lines[start - 1:end]):
            raise ValueError("Evidence excerpt is not the exact collected line range: " + e["id"])
        if e["kind"] == "implementation" and a["artifact_type"] != "source":
            raise ValueError("Implementation evidence must cite source, not documentation claims")
        if e["kind"] == "recorded_outcome" and a["artifact_type"] not in {"record", "release"}:
            raise ValueError("Recorded outcomes need a committed record or release snapshot: " + e["id"])
        if e["kind"] == "attribution":
            if (a["artifact_type"] != "history" or a["projection"] != "public_metadata"
                    or not json.loads(a["text"]).get("subject_authored")
                    or a["source_url"] != "https://github.com/" + a["repo"] + "/commit/" + json.loads(a["text"]).get("commit", "")):
                raise ValueError("Attribution needs a public commit mapped directly to the scoped subject")
        for ref in e["contrary_evidence_ids"]:
            if ref not in evidence or ref == e["id"]:
                raise ValueError("Invalid contrary evidence reference")
        if "link_label" in e:
            check_prose(e["link_label"])
        for key in ("observation", "supports", "limits"):
            check_prose(e[key])
    titles, ids = set(), set()
    for obs in ledger["observations"]:
        if obs["id"] in ids or obs["title"].casefold() in titles:
            raise ValueError("Observations must be distinct")
        ids.add(obs["id"])
        titles.add(obs["title"].casefold())
        if any(ref not in evidence for ref in obs["evidence_ids"]):
            raise ValueError("Observation references missing evidence")
        cited = [evidence[ref] for ref in obs["evidence_ids"]]
        if not any(e["kind"] in {"implementation", "recorded_outcome"} for e in cited):
            raise ValueError("Claims or attribution alone cannot establish engineering behaviour; use fewer observations")
        if obs["attribution"] == "documented_contribution" and not any(e["kind"] == "attribution" for e in cited):
            raise ValueError("Personal attribution requires direct contribution evidence")
        if obs["attribution"] == "documented_contribution":
            contributions = [artifacts[e["artifact_id"]] for e in cited if e["kind"] == "attribution"]
            for e in cited:
                a = artifacts[e["artifact_id"]]
                if e["kind"] in {"implementation", "recorded_outcome"} and not any(
                    h["repo"] == a["repo"] and a["path"] in json.loads(h["text"]).get("changed_paths", [])
                    for h in contributions
                ):
                    raise ValueError("Contribution history must touch each attributed implementation/outcome path")
        for key in ("title", "statement", "limit"):
            check_prose(obs[key])
    for question in ledger["questions"]:
        check_prose(question)
    for key in ("display_name", "executive_summary"):
        if key in ledger:
            check_prose(ledger[key])
    if ledger.get("executive_summary") and not ledger["observations"]:
        raise ValueError("An executive summary needs supported observations to summarise")
    check_prose(ledger["analysis_model_information"])
    return scope, collection, ledger


def plain(text: str) -> str:
    return re.sub(r"([\\`*_{}\[\]#|])", r"\\\1", text)


def compose(data: dict) -> str:
    def link(label: str, url: str) -> str:
        return "[" + plain(label) + "](" + url + ")"

    lines = [f"# {TITLE}", "", "## " + plain(data["subject"]), "", plain(data["date_line"]), "",
             CREDIT, "", link(PROJECT_URL.removeprefix("https://"), PROJECT_URL), "",
             "---", "", "## Scope", "",
             " · ".join(link(*ref) for ref in data["repositories"]), "", SCOPE_LIMIT + " " + METHOD, "",
             "## Executive Work Profile", "", plain(data["overview"]), ""]
    if data["observations"]:
        lines += ["## Observed Work Behaviours", ""]
    for title, statement, refs, limit in data["observations"]:
        lines += ["### " + plain(title), "", plain(statement), "",
                  "**Evidence:** " + " · ".join(link(*ref) for ref in refs), "",
                  "**Limit:** " + plain(limit), ""]
    lines += ["## Questions to Discuss", ""] + ["- " + plain(q) for q in data["questions"]] + [
        "", plain(data["check_line"]), ""]
    result = "\n".join(lines)
    visible = re.sub(r"\]\([^)]*\)", "]", result)
    if len(visible.split()) > 650:
        raise ValueError("Brief exceeds the 650-word one-page budget; reduce observations or prose")
    return result


def artifact_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render(run: Path, *, pdf: bool = False) -> Path:
    scope, collection, ledger = validate_evidence(run)
    generated_at = utc_now_iso()
    data = report_data(scope, collection, ledger, generated_at)
    text, html = compose(data), compose_html(data)
    target, html_path, pdf_path = (run / f"brief.{ext}" for ext in ("md", "html", "pdf"))
    # Stage PDF generation first so a broken local renderer cannot replace an
    # existing validated report with a partial set of new output files.
    pdf_bytes = None
    if pdf or pdf_path.exists():
        with tempfile.TemporaryDirectory(prefix="workovercv-html-") as tmp:
            staged_html = Path(tmp) / "brief.html"
            staged_html.write_bytes(html.encode("utf-8"))
            pdf_bytes = print_pdf(staged_html)
    target.write_bytes(text.encode("utf-8"))
    html_path.write_bytes(html.encode("utf-8"))
    outputs = [target, html_path]
    if pdf_bytes is not None:
        pdf_path.write_bytes(pdf_bytes)
        outputs.append(pdf_path)
    record = {
        "provenance": {"message": CREDIT, "project_url": PROJECT_URL, "snapshot_at": collection["collected_at"],
                       "generated_at": generated_at, "analysis": ledger["analysis_model_information"]},
        "status": "passed", "validated_at": generated_at, "evidence_sha256": digest(ledger),
        "brief_sha256": artifact_hash(target),
        "outputs": {path.name: artifact_hash(path) for path in outputs},
        "limit": "Structural and wording checks; interpretation requires reviewer judgement.",
    }
    (run / "validation.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
    return target


def validate(run: Path) -> None:
    scope, collection, ledger = validate_evidence(run)
    record = read_json(run / "validation.json")
    provenance = record.get("provenance", {})
    expected = {"message": CREDIT, "project_url": PROJECT_URL, "snapshot_at": collection["collected_at"],
                "generated_at": record.get("validated_at"), "analysis": ledger["analysis_model_information"]}
    if provenance != expected or not isinstance(expected["generated_at"], str):
        raise ValueError("Missing or stale report provenance; rerun render")
    data = report_data(scope, collection, ledger, expected["generated_at"])
    for name, content in (("brief.md", compose(data)), ("brief.html", compose_html(data))):
        if (run / name).read_bytes() != content.encode("utf-8"):
            raise ValueError(name + " does not match validated evidence; rerun render")
    names = ["brief.md", "brief.html"]
    if "brief.pdf" in record.get("outputs", {}) or (run / "brief.pdf").exists():
        names.append("brief.pdf")
    if (record.get("status") != "passed" or record.get("evidence_sha256") != digest(ledger)
            or record.get("outputs") != {name: artifact_hash(run / name) for name in names}
            or record.get("brief_sha256") != artifact_hash(run / "brief.md")):
        raise ValueError("Report artifact hashes do not match; rerun render")
