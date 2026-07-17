from pathlib import Path
import csv, re, sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
errors = []
warnings = []

# Verify nav targets.
mkdocs = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
nav_paths = re.findall(r"(?:^|:\s)([0-9A-Za-z_./-]+\.md)\s*$", mkdocs, flags=re.M)
for rel in nav_paths:
    if not (DOCS / rel).exists():
        errors.append(f"Missing nav page: docs/{rel}")

# Verify front matter and status.
allowed = {"stub", "draft", "review", "verified", "deprecated"}
for path in DOCS.rglob("*.md"):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"Missing front matter: {path.relative_to(ROOT)}")
        continue
    m = re.search(r"^status:\s*(\S+)\s*$", text, flags=re.M)
    if not m or m.group(1) not in allowed:
        errors.append(f"Invalid status: {path.relative_to(ROOT)}")
    if "last_verified:" not in text:
        errors.append(f"Missing last_verified: {path.relative_to(ROOT)}")

# Verify local Markdown links in docs.
link_re = re.compile(r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)]+)\)")
for path in DOCS.rglob("*.md"):
    text = path.read_text(encoding="utf-8")
    for target in link_re.findall(text):
        target = target.split('#', 1)[0]
        if not target:
            continue
        dest = (path.parent / target).resolve()
        if not dest.exists():
            errors.append(f"Broken local link: {path.relative_to(ROOT)} -> {target}")

# Verify claim pages and source ids are present.
sources_text = (ROOT / "research/sources.yaml").read_text(encoding="utf-8")
source_ids = set(re.findall(r"^\s*- id:\s*(\S+)\s*$", sources_text, flags=re.M))
with (ROOT / "research/claims.csv").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        page = ROOT / row['page']
        if not page.exists():
            errors.append(f"Claim {row['claim_id']} references missing page: {row['page']}")
        for sid in filter(None, re.split(r"[;| ]+", row['source_ids'])):
            if sid not in source_ids:
                errors.append(f"Claim {row['claim_id']} references unknown source: {sid}")

if warnings:
    print("Warnings:")
    for item in warnings:
        print(" -", item)
if errors:
    print("Errors:")
    for item in errors:
        print(" -", item)
    sys.exit(1)
print(f"OK: {len(list(DOCS.rglob('*.md')))} docs pages, {len(nav_paths)} nav entries, {len(source_ids)} sources")
