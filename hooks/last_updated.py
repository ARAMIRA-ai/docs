"""Show when each page last changed, for readers and for machines.

The date comes from the page's front matter (`updated: YYYY-MM-DD`) if set,
otherwise from the last git commit that touched the file. The hook appends a
visible "Last updated" line to the page and stores the date in
page.meta["updated"], which overrides/main.html puts into the page's JSON-LD
(dateModified). Without git history (and no front matter) the page gets no
date rather than a wrong one, so CI must clone with full history
(GIT_DEPTH: 0 in .gitlab-ci.yml).
"""
import datetime
import os
import subprocess


def _git_date(path):
    try:
        out = subprocess.run(
            ["git", "-c", "safe.directory=*", "log", "-1", "--format=%cs", "--", os.path.basename(path)],
            cwd=os.path.dirname(path), capture_output=True, text=True, timeout=10,
        ).stdout.strip()
        return datetime.date.fromisoformat(out) if out else None
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def on_page_markdown(markdown, page, **kwargs):
    updated = page.meta.get("updated")
    if isinstance(updated, str):
        try:
            updated = datetime.date.fromisoformat(updated)
        except ValueError:
            updated = None
    if not isinstance(updated, datetime.date):
        updated = _git_date(page.file.abs_src_path)
    if updated is None:
        page.meta.pop("updated", None)
        return markdown
    page.meta["updated"] = updated.isoformat()
    human = f"{updated.day} {updated:%B %Y}"
    return (
        markdown.rstrip()
        + f'\n\n<p class="aramira-updated">Last updated: '
        f'<time datetime="{updated.isoformat()}">{human}</time></p>\n'
    )
