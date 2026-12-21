#!/usr/bin/env python3
"""Dependency-free static validation; not a live District integration test."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/movie-seat-watcher/SKILL.md"
EXPECTED = {
    "README.md", "LICENSE", ".gitignore", "scripts/validate.py",
    "scripts/test_validate.py",
    "skills/movie-seat-watcher/references/setup.md",
    "skills/movie-seat-watcher/SKILL.md",
    "skills/movie-seat-watcher/examples/bengaluru.md",
    "assets/movie-seat-watcher.png",
}


def validate(root=ROOT):
    errors = []
    files = {p.relative_to(root).as_posix(): p for p in root.rglob("*")
             if p.is_file() and ".git" not in p.relative_to(root).parts
             and "__pycache__" not in p.relative_to(root).parts}
    for name in sorted(EXPECTED - files.keys()):
        errors.append(f"Missing required file: {name}")
    for name in sorted(files.keys() - EXPECTED):
        errors.append(f"Unexpected file; review before publishing: {name}")
    skill = root / "skills/movie-seat-watcher/SKILL.md"
    if not skill.is_file():
        return errors
    text = skill.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) != 3 or parts[0].strip():
        errors.append("Missing frontmatter")
    else:
        meta = dict(re.findall(r"^([a-z]+):\s*(.+)$", parts[1], re.M))
        if meta.get("name") != "movie-seat-watcher":
            errors.append("Skill name mismatch")
        desc = meta.get("description", "").strip('\"\'')
        if not desc or len(desc) > 60:
            errors.append("Description must contain 1-60 characters")
        if meta.get("license") != "MIT" or meta.get("version") != "1.0.0":
            errors.append("Missing release/license metadata")
    for section in ("When to Use", "Procedure", "Pitfalls", "Verification"):
        if f"## {section}" not in text:
            errors.append(f"Missing section: {section}")
    readme = root / "README.md"
    readme_text = readme.read_text(encoding="utf-8") if readme.is_file() else ""
    for safeguard in (
        "Never call `act` or `pay`", "exact `available` status",
        "physical adjacency", "date-by-venue coverage matrix",
        "explicit user-provided schedule", "finite run count",
        "Read back every created job", "Do not fire an immediate test",
        "Do not search, extract, or browse", "one-time checks always return",
    ):
        target = text if safeguard != "one-time checks always return" else readme_text
        if safeguard.lower() not in target.lower():
            errors.append(f"Missing safeguard: {safeguard}")
    for detail in (
        "hermes skills install pradsdev/movie-seat-watcher/skills/movie-seat-watcher",
        "npx skills add pradsdev/movie-seat-watcher --skill movie-seat-watcher --agent hermes-agent",
        "skills/movie-seat-watcher/references/setup.md",
        "OAuth", "personal use/testing", "Instructions, not a sandbox",
    ):
        if detail not in readme_text:
            errors.append(f"Missing onboarding detail: {detail}")
    if "[references/setup.md](references/setup.md)" not in text:
        errors.append("Missing installed setup guide reference")
    # Construct patterns so the scanner does not flag its own rule text.
    private_patterns = [
        r"/opt/" + r"data(?:/|\b)", r"/Users/" + r"[A-Za-z0-9_-]+/",
        r"/home/" + r"[A-Za-z0-9_-]+/", r"gh[pousr]_" + r"[A-Za-z0-9]{20,}",
        r"github_pat_" + r"[A-Za-z0-9_]{20,}",
        r"-----BEGIN " + r"(?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        r"https://(?:canary\.|ptb\.)?discord(?:app)?\.com/api/" + r"webhooks/",
        r"[A-Za-z0-9._%+-]+" + r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    ]
    for name, path in files.items():
        if path.is_symlink():
            errors.append(f"Symlink not allowed: {name}")
            continue
        # The reviewed README banner is binary, not a text/secret-scan target.
        if name == "assets/movie-seat-watcher.png":
            if not path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
                errors.append(f"Invalid PNG signature: {name}")
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            errors.append(f"Unreadable text file: {name}")
            continue
        for pattern in private_patterns:
            if re.search(pattern, content):
                errors.append(f"Potential private data: {name}")
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)]+)\)", content):
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", link) or link.startswith("#"):
                    continue
                target = (path.parent / link.split("#", 1)[0]).resolve()
                if not target.is_relative_to(root.resolve()) or not target.is_file():
                    errors.append(f"Broken or escaping reference: {name}: {link}")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("FAIL\n" + "\n".join(problems))
        sys.exit(1)
    print("PASS: package metadata, safety rules, references, layout, and private-data checks")
