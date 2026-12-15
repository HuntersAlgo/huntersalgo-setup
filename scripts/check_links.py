"""Check that relative links and images in this repo's Markdown files resolve.

    python scripts/check_links.py

Reads every .md file outside .git and node_modules. A relative link must point
to a file or folder that exists, and a #fragment must match a heading in the
target Markdown file. Every image needs alt text. Web links are not fetched.
Standard library only. Exits 1 if anything is wrong.
"""
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", "node_modules"}
FENCE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
COMMENT = re.compile(r"<!--.*?-->", re.S)
MD_LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_TAG = re.compile(r"<(a|img)\b[^>]*?\b(?:href|src)=\"([^\"]+)\"[^>]*>", re.I)
ALT = re.compile(r"\balt=\"([^\"]*)\"", re.I)
HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)

problems = []
_anchors = {}


def prose(path):
    """File text without fenced code blocks or HTML comments."""
    return COMMENT.sub("", FENCE.sub("", path.read_text(encoding="utf-8")))


def anchors(path):
    """Heading anchors as GitHub generates them, including -1, -2 for repeats."""
    if path not in _anchors:
        seen, found = {}, set()
        for heading in HEADING.findall(prose(path)):
            text = re.sub(r"<[^>]+>", "", heading)
            text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
            slug = re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")
            count = seen.get(slug, 0)
            found.add(slug if count == 0 else f"{slug}-{count}")
            seen[slug] = count + 1
        _anchors[path] = found
    return _anchors[path]


def check(md):
    text = prose(md)
    name = md.relative_to(ROOT).as_posix()
    targets = []
    for bang, label, target in MD_LINK.findall(text):
        if bang and not label.strip():
            problems.append(f"{name}: image {target} has no alt text")
        targets.append(target)
    for tag in HTML_TAG.finditer(text):
        kind, target = tag.groups()
        if kind.lower() == "img":
            alt = ALT.search(tag.group(0))
            if not alt or not alt.group(1).strip():
                problems.append(f"{name}: image {target} has no alt text")
        targets.append(target)
    for target in targets:
        if SCHEME.match(target):
            continue
        path_part, _, fragment = target.partition("#")
        dest = (md.parent / path_part).resolve() if path_part else md
        if not dest.exists():
            problems.append(f"{name}: link target {target} does not exist")
            continue
        if fragment and dest.suffix == ".md" and fragment not in anchors(dest):
            where = os.path.relpath(dest, ROOT).replace(os.sep, "/")
            problems.append(f"{name}: no heading for #{fragment} in {where}")


def main():
    files = sorted(
        p for p in ROOT.rglob("*.md")
        if not SKIP & set(p.relative_to(ROOT).parts)
    )
    for md in files:
        check(md)
    if problems:
        print("\n".join(problems))
        print(f"{len(problems)} link problem(s).")
        return 1
    print(f"Links OK in {len(files)} Markdown file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
