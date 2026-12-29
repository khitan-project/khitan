"""Checks the pages: every relative link and picture exists, and the main scores agree on every page that gives them."""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parents[2]
pages = {p.name: p.read_text(encoding="utf-8") for p in root.glob("*.md")}
problems = []
for name, text in pages.items():
    for target in re.findall(r"\]\(([^)]+)\)|(?:src|srcset|href)=\"([^\"]+)\"", text):
        t = (target[0] or target[1]).split("#")[0]
        if t and not re.match(r"[a-z]+:", t) and not (root / t).exists():
            problems.append(f"{name}: {t} does not exist")
for score in ("92.3%", "85.4%", "78.5%", "86.4%", "74.7%"):
    for name in ("README.md", "RESULTS.md", "AGENTS.md"):
        if score not in pages[name]:
            problems.append(f"{name}: {score} is missing")
print("\n".join(problems) or f"{len(pages)} pages checked")
sys.exit(bool(problems))
