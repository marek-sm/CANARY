"""Every relative link in a tracked Markdown file resolves (Gate 5's "links agree" item).

A link resolves when its target exists relative to the file that holds it, and an anchor into a
Markdown file matches one of its headings. External links aren't checked: CI makes no network call.
"""

import re
import subprocess
from pathlib import Path

from tests.test_status_consistency import LINK, heading_slugs

ROOT = Path(__file__).resolve().parents[1]


def tracked_markdown(root=ROOT):
    out = subprocess.run(["git", "ls-files", "*.md"], cwd=root, check=True, capture_output=True, text=True).stdout
    return [root / line for line in out.splitlines() if line and (root / line).is_file()]


def broken_links(path, root=ROOT):
    """Each relative link in ``path`` whose file or heading doesn't exist."""
    text = path.read_text(encoding="utf-8")
    broken = []
    for target in LINK.findall(text):
        if re.match(r"[a-z][a-z0-9+.-]*:", target):
            continue
        file_part, _, anchor = target.partition("#")
        dest = (path.parent / file_part).resolve() if file_part else path
        if not dest.exists():
            broken.append(f"{path.relative_to(root)}: {target} does not exist")
        elif anchor and dest.suffix == ".md" and anchor not in heading_slugs(dest.read_text(encoding="utf-8")):
            broken.append(f"{path.relative_to(root)}: {target} matches no heading")
    return broken


def test_tracked_markdown_links_resolve():
    files = tracked_markdown()
    assert files, "git ls-files found no Markdown files"
    broken = [line for path in files for line in broken_links(path)]
    assert not broken, "broken relative links:\n" + "\n".join(broken)


def test_broken_link_detected(tmp_path):
    (tmp_path / "sub").mkdir()
    page = tmp_path / "sub" / "page.md"
    page.write_text("# Top\n\n[ok](page.md#top) [root-relative](sub/page.md) [bad](#nowhere) [web](https://x.test)\n",
                    encoding="utf-8")
    assert broken_links(page, tmp_path) == [
        "sub/page.md: sub/page.md does not exist",
        "sub/page.md: #nowhere matches no heading",
    ]
