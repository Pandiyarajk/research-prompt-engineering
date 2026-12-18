"""Check the course Markdown for broken links, dashes and private data.

Author: Pandiyaraj Karuppasamy
Date: Dec-18-2026

Usage: python scripts/check_course.py [repo_root]

Checks every .md file (outside .git) for:
  * relative links whose target file does not exist;
  * em and en dashes (the style guide uses commas, colons or hyphens);
  * private IPv4 addresses (10.x, 172.16-31.x, 192.168.x);
  * email addresses outside the reserved example domains.
Prints one line per problem and exits 1 if any are found.
"""

import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
SKIP_LINK = ("http://", "https://", "mailto:", "#")
DASHES = ("\u2013", "\u2014")
PRIVATE_IP_RE = re.compile(
    r"\b(10\.\d{1,3}|172\.(1[6-9]|2\d|3[01])|192\.168)\.\d{1,3}\.\d{1,3}\b"
)
EMAIL_RE = re.compile(r"[\w.+-]+@([\w-]+\.)+[a-z]{2,}", re.IGNORECASE)
EXAMPLE_DOMAINS = re.compile(
    r"@([\w-]+\.)*(example\.(com|org|net)|example)$", re.IGNORECASE
)


def without_code_fences(lines):
    """Blank out lines inside fenced code blocks, keeping line numbers.

    Args:
        lines (list[str]): File lines.

    Returns:
        list[str]: Lines with fenced content replaced by empty strings.
    """
    out, in_fence = [], False
    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append("")
        else:
            out.append("" if in_fence else line)
    return out


def link_problems(md_file, lines):
    """Find relative links that do not resolve.

    Args:
        md_file (Path): File being checked.
        lines (list[str]): Its lines.

    Returns:
        list[tuple[int, str]]: (line number, message) pairs.
    """
    found = []
    for num, line in enumerate(without_code_fences(lines), 1):
        for target in LINK_RE.findall(line):
            path = target.split("#", 1)[0]
            if target.startswith(SKIP_LINK) or not path:
                continue
            if not (md_file.parent / path).exists():
                found.append((num, f"broken link: {target}"))
    return found


def text_problems(lines):
    """Find dashes, private IPs and non-example email addresses.

    Args:
        lines (list[str]): File lines, code blocks included.

    Returns:
        list[tuple[int, str]]: (line number, message) pairs.
    """
    found = []
    for num, line in enumerate(lines, 1):
        if any(dash in line for dash in DASHES):
            found.append((num, "em or en dash"))
        if PRIVATE_IP_RE.search(line):
            found.append((num, "private IP address"))
        for match in EMAIL_RE.finditer(line):
            if not EXAMPLE_DOMAINS.search(match.group(0)):
                found.append((num, f"email outside example domains: {match.group(0)}"))
    return found


def main():
    """Run all checks over the repo and print the problems.

    Returns:
        int: 1 when a problem is found, else 0.
    """
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    files = [p for p in sorted(root.rglob("*.md")) if ".git" not in p.parts]
    total = 0
    for md_file in files:
        lines = md_file.read_text(encoding="utf-8").splitlines()
        for num, msg in link_problems(md_file, lines) + text_problems(lines):
            total += 1
            print(f"{md_file.relative_to(root)}:{num}: {msg}")
    print(f"Checked {len(files)} files, {total} problems")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
