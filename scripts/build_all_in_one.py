from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUT = ROOT / "dist" / "Anima_Bible_All_in_One_v3.0-alpha.md"


def parse_nav(text: str):
    # Keep this dependency-free: collect Markdown paths in mkdocs.yml order.
    return re.findall(r"(?:^|:\s)([0-9A-Za-z_./-]+\.md)\s*$", text, flags=re.M)


def strip_front_matter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5:]
    return text


def main():
    nav = parse_nav((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    chunks = ["# Anima Bible — All in One\n\n> 自动生成，请勿直接编辑。\n"]
    seen = set()
    for rel in nav:
        if rel in seen:
            continue
        seen.add(rel)
        path = DOCS / rel
        if not path.exists():
            raise FileNotFoundError(path)
        chunks.append("\n\n---\n\n")
        chunks.append(strip_front_matter(path.read_text(encoding="utf-8")).strip())
        chunks.append("\n")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("".join(chunks), encoding="utf-8")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
