"""Check repository-relative inline links without reading ignored local notes."""

from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "AGENTS.md", "README.md", "docs/PROJECT.md", "docs/ROADMAP.md",
    "docs/ARCHITECTURE.md", "docs/RAG.md", "docs/TESTING.md",
    "docs/decisions/README.md", ".github/pull_request_template.md",
)
files = subprocess.check_output(
    ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
    cwd=ROOT, text=True,
).split("\0")
paths = {ROOT / name for name in files if name}
errors = []
for name in REQUIRED:
    path = ROOT / name
    if path not in paths or not path.is_file() or not path.read_text().strip():
        errors.append(f"Missing or empty handbook file: {name}")

for path in sorted(paths):
    if path.suffix != ".md" or not path.is_file():
        continue
    fenced = False
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        for url in re.findall(r"\]\(([^\s)]+)\)", line):
            link = urlsplit(url)
            if link.scheme or link.netloc or not link.path:
                continue
            target = (path.parent / unquote(link.path)).resolve()
            if target not in paths or not target.is_file():
                errors.append(f"{path.relative_to(ROOT)}:{number}: missing file {url}")

if errors:
    raise SystemExit("\n".join(errors))
print("Handbook files and relative file links OK")
