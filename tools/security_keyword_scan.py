from pathlib import Path
import re

exclude = {".git", ".venv", "venv", "__pycache__", "build", "dist", ".idea"}
patterns = [
    r"(?<!literal_)eval\s*\(",
    r"\bexec\s*\(",
    r"os\.system\s*\(",
    r"subprocess\.",
    r"\bpickle\.",
]

findings = []

for path in Path(".").rglob("*.py"):
    if any(part in exclude for part in path.parts):
        continue
    text = path.read_text(encoding="utf-8", errors="ignore")
    for line_no, line in enumerate(text.splitlines(), 1):
        for pattern in patterns:
            if re.search(pattern, line):
                findings.append((str(path), line_no, line.strip()))

if findings:
    for file_path, line_no, content in findings:
        print(f"{file_path}:{line_no}: {content}")
    raise SystemExit(1)

print("No dangerous keyword pattern found.")
