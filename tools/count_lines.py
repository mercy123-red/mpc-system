from pathlib import Path

exclude = {".git", ".venv", "venv", "__pycache__", "build", "dist", ".idea"}
total_files = 0
total_lines = 0
items = []

for path in sorted(Path(".").rglob("*.py")):
    if any(part in exclude for part in path.parts):
        continue
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    valid_lines = [line for line in lines if line.strip()]
    count = len(valid_lines)
    total_files += 1
    total_lines += count
    items.append((str(path), count))

for file_path, count in items:
    print(f"{file_path}: {count}")

print(f"Total Python files: {total_files}")
print(f"Total valid Python lines: {total_lines}")
