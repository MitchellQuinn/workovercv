"""Shared presentation and optional local PDF export for validated WorkOverCV reports."""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import time
from datetime import date
from html import escape
from importlib.resources import files
from pathlib import Path

from . import __version__

TITLE = "Work Behaviour Profile Summary"
PROJECT_URL = "https://github.com/MitchellQuinn/workovercv"
CREDIT = f"Generated with the WorkOverCV agentic workflow (v{__version__}), available at:"
METHOD = ("An AI-assisted review recorded observations and their limits in an evidence ledger. "
          "WorkOverCV checked cited excerpts against the pinned public snapshots. "
          "Those checks did not verify the interpretations.")
SCOPE_LIMIT = ("Static public snapshots; no sample code executed. "
               "Unless linked to a specific contribution, observations describe the project; "
               "individual authorship is not established. The samples do not establish day-to-day collaboration.")
MONTHS = ("January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December")


def dateline(value: str) -> str:
    d = date.fromisoformat(value[:10])
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def report_data(scope: dict, collection: dict, ledger: dict, generated_at: str) -> dict:
    artifacts = {a["artifact_id"]: a for a in collection["artifacts"]}
    evidence = {e["id"]: e for e in ledger["evidence"]}
    rows = []
    for obs in ledger["observations"]:
        refs = list(obs["evidence_ids"])
        for ref in obs["evidence_ids"]:
            refs.extend(evidence[ref]["contrary_evidence_ids"])
        examples = []
        for ref in dict.fromkeys(refs):
            e = evidence[ref]
            a = artifacts[e["artifact_id"]]
            url = a["source_url"]
            if a["projection"] == "verbatim":
                url += f"#L{e['line_start']}-L{e['line_end']}"
            examples.append((e.get("link_label", e["observation"]), url))
        limit = obs["limit"]
        if obs["attribution"] == "documented_contribution":
            limit += " Contribution attribution is bounded to the linked commit; it does not establish sole authorship."
        rows.append((obs["title"].rstrip("."), obs["statement"], examples, limit))
    return {
        "subject": ledger.get("display_name", scope["subject"]),
        "date_line": ("Evidence snapshot captured " + dateline(collection["collected_at"])
                      + " · Report generated " + dateline(generated_at)),
        "check_line": ("Snapshot: " + collection["collected_at"] + ". Analysis provenance: "
                       + ledger["analysis_model_information"].rstrip(".") + "."),
        "repositories": [(r["repo"].split("/", 1)[1], "https://github.com/" + r["repo"] + "/tree/" + r["revision"])
                         for r in scope["repositories"]],
        "overview": ledger.get("executive_summary") or (
            "The examples below describe what the public work shows and where the evidence stops." if rows else
            "The collected samples do not yet support a documented engineering-behaviour observation."
        ),
        "observations": rows,
        "questions": ledger["questions"],
    }


def compose_html(data: dict) -> str:
    def link(label: str, url: str) -> str:
        return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'

    css = files("workovercv").joinpath("profile.css").read_text(encoding="utf-8")
    body = [
        "<!doctype html>", '<html lang="en-GB"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<title>{TITLE} | {escape(data["subject"])}</title><style>{css}</style></head>',
        "<body><header>", f"<h1>{TITLE}</h1>", f'<div class="name">{escape(data["subject"])}</div>',
        f'<div class="meta">{escape(data["date_line"])}<br>{CREDIT}<br>{link(PROJECT_URL.removeprefix("https://"), PROJECT_URL)}</div>',
        "</header><main><h2>Scope</h2>",
        "<p>" + " · ".join(link(*ref) for ref in data["repositories"]) + "</p>",
        f'<p class="small">{SCOPE_LIMIT} {METHOD}</p>',
        f'<h2>Executive Work Profile</h2><p>{escape(data["overview"])}</p>',
    ]
    if data["observations"]:
        body.append("<h2>Observed Work Behaviours</h2>")
    for title, statement, refs, limit in data["observations"]:
        body += [
            f"<article><h3>{escape(title)}</h3><p>{escape(statement)}</p>",
            '<p class="evidence"><strong>Evidence:</strong> '
            + " · ".join(link(*ref) for ref in refs) + "</p>",
            f'<p class="limit"><strong>Limit:</strong> {escape(limit)}</p></article>',
        ]
    body += ['<section class="notes"><h2>Questions to Discuss</h2><ul>']
    body += [f"<li>{escape(question)}</li>" for question in data["questions"]]
    body += [f'</ul><p class="small provenance">{escape(data["check_line"])}</p></section></main></body></html>', ""]
    return "\n".join(body)


def print_pdf(source: Path) -> bytes:
    """Render only our own local HTML; never open or execute repository work samples."""
    browser = next((path for command in ("msedge", "chromium", "chromium-browser", "google-chrome", "chrome")
                    if (path := shutil.which(command))), None)
    if not browser and os.name == "nt":
        for key in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA"):
            if not (root := os.environ.get(key)):
                continue
            for rel in ("Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe"):
                candidate = Path(root) / rel
                if candidate.is_file():
                    browser = str(candidate)
                    break
            if browser:
                break
    if not browser:
        raise RuntimeError("PDF export needs an installed Edge, Chrome or Chromium browser. Render without --pdf for HTML and Markdown.")
    with tempfile.TemporaryDirectory(prefix="workovercv-pdf-", ignore_cleanup_errors=True) as tmp:
        root = Path(tmp)
        target = root / "brief.pdf"
        flags = [
            browser, "--headless=new", "--disable-gpu", "--disable-background-networking",
            "--no-first-run", "--no-pdf-header-footer", f"--user-data-dir={root / 'browser'}",
            f"--print-to-pdf={target}", source.resolve().as_uri(),
        ]
        try:
            result = subprocess.run(flags, timeout=40, check=False, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL,
                                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError("Local browser timed out exporting WorkOverCV PDF") from exc
        if result.returncode:
            raise RuntimeError(f"Local browser failed to export WorkOverCV PDF (exit {result.returncode})")
        for _ in range(30):  # Windows may hand off printing before its launcher exits.
            try:
                pdf = target.read_bytes()
                if pdf.startswith(b"%PDF-") and pdf.rstrip().endswith(b"%%EOF"):
                    return pdf
            except (FileNotFoundError, PermissionError):
                pass
            time.sleep(0.2)
        raise RuntimeError("Local browser did not produce a complete PDF")

