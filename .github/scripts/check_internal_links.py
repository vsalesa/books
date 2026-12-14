#!/usr/bin/env python3
"""Check internal (relative) links in Markdown files.

Scans every *.md file in the repository, extracts inline links/images,
reference-style link definitions and HTML href/src attributes, and verifies
that relative targets exist. External URLs, mailto:, pure anchors and
template placeholders are ignored. Code blocks and inline code are skipped.

Known unresolved links can be listed in .github/link-check-allowlist.txt
(one per line:  source/path.md -> target   # reason). Allowlisted links are
reported separately and do not fail the check; any other broken link does.

Writes a Markdown report to link-report.md (or argv[1]) and exits 1 when
non-allowlisted broken links are found.
"""
import os
import re
import sys
from collections import defaultdict
from urllib.parse import unquote, urlsplit

ROOT = os.getcwd()
ALLOWLIST = os.path.join(ROOT, ".github", "link-check-allowlist.txt")
REPORT = sys.argv[1] if len(sys.argv) > 1 else "link-report.md"

INLINE = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\s*\)")
REFDEF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)", re.M)
HTMLATTR = re.compile(r"(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", re.I)
FENCE = re.compile(r"^(```|~~~)", re.M)
INLINE_CODE = re.compile(r"`[^`\n]*`")


def strip_code(text):
    out, pos, in_fence = [], 0, False
    for line in text.splitlines(keepends=True):
        if FENCE.match(line):
            in_fence = not in_fence
            out.append("\n")
            continue
        out.append("\n" if in_fence else INLINE_CODE.sub("", line))
    return "".join(out)


def targets(text):
    clean = strip_code(text)
    found = []
    for rx in (INLINE, REFDEF, HTMLATTR):
        for m in rx.finditer(clean):
            t = m.group(1).strip().strip("<>")
            line = clean.count("\n", 0, m.start()) + 1
            found.append((line, t))
    return found


def is_internal(t):
    if not t or t.startswith(("#", "mailto:", "tel:", "data:", "javascript:")):
        return False
    if "://" in t or t.startswith("//"):
        return False
    if any(c in t for c in "{}<>|") or t.startswith(("http:", "https:")):
        return False
    return True


def main():
    all_paths, md_files = [], []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in filenames:
            rel = os.path.relpath(os.path.join(dirpath, fn), ROOT)
            all_paths.append(rel)
            if fn.lower().endswith(".md"):
                md_files.append(rel)
    by_basename = defaultdict(list)
    for p in all_paths:
        by_basename[os.path.basename(p)].append(p)

    allow = set()
    if os.path.exists(ALLOWLIST):
        for raw in open(ALLOWLIST, encoding="utf-8"):
            raw = raw.split("#", 1)[0].strip()
            if "->" in raw:
                src, tgt = (s.strip() for s in raw.split("->", 1))
                allow.add((src, tgt))

    broken, known, checked = [], [], 0
    for rel in sorted(md_files):
        try:
            text = open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        for line, t in targets(text):
            if not is_internal(t):
                continue
            path_part = unquote(urlsplit(t).path)
            if not path_part:
                continue
            checked += 1
            if path_part.startswith("/"):
                resolved = os.path.normpath(path_part.lstrip("/"))
            else:
                resolved = os.path.normpath(os.path.join(os.path.dirname(rel), path_part))
            if resolved.startswith(".."):
                ok = False
            else:
                ok = os.path.exists(os.path.join(ROOT, resolved))
            if not ok:
                entry = (rel, line, t, resolved)
                (known if (rel, t) in allow else broken).append(entry)

    def fmt(entries):
        lines = []
        for rel, line, t, resolved in entries:
            cands = by_basename.get(os.path.basename(urlsplit(t).path), [])
            cand = "; candidates: " + ", ".join(f"`{c}`" for c in cands[:6]) if cands else "; no file with that name in repo"
            lines.append(f"- `{rel}:{line}` -> `{t}` (resolves to `{resolved}`){cand}")
        return lines

    report = [
        "<!-- internal-link-check -->",
        "## Internal link check",
        "",
        f"- Markdown files scanned: {len(md_files)}",
        f"- Internal links checked: {checked}",
        f"- Broken (not allowlisted): {len(broken)}",
        f"- Known unresolved (allowlisted): {len(known)}",
        "",
    ]
    if broken:
        report += ["### Broken links", ""] + fmt(broken) + [""]
    if known:
        report += ["### Known unresolved (allowlisted, documented in PR)", ""] + fmt(known) + [""]
    if not broken and not known:
        report += ["All internal links resolve.", ""]
    open(REPORT, "w", encoding="utf-8").write("\n".join(report))
    print("\n".join(report))
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
