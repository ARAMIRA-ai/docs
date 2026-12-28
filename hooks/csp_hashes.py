"""Fail the build when an inline script is not in the CSP hash list.

The docs site is served with a Content-Security-Policy that allows the inline
scripts Material for MkDocs writes into every page by their sha256 hash — the
`script-src` in security-headers-docs.conf on web-ara. A Material upgrade that
changes one of those scripts would otherwise leave the docs half-working: the
browser blocks the script and only the console says why.

This hook hashes every inline <script> of the built site and compares the set
with csp-inline-script-hashes.txt:

- a hash no page lists is an error: add it to that file and to the nginx policy;
- a listed hash no page uses is an error too, so the list cannot drift.

An inline event handler (on...=) and a javascript: URL are rejected as well:
a hash-based policy cannot allow those without 'unsafe-hashes'.

The JSON blocks (type="application/json" for the theme config, and
type="application/ld+json") are data, not scripts; the browser does not run
them and they need no hash.
"""
import base64
import hashlib
import pathlib
import re

from mkdocs.exceptions import PluginError

HASHES_FILE = "csp-inline-script-hashes.txt"

_SCRIPT = re.compile(r"<script(?![^>]*\ssrc=)([^>]*)>(.*?)</script>", re.S | re.I)
_HANDLER = re.compile(r"<[a-z][^>]*\son[a-z]+\s*=", re.I)
_JS_URL = re.compile(r"javascript:", re.I)


def _sha256(text):
    return "sha256-" + base64.b64encode(hashlib.sha256(text.encode()).digest()).decode()


def _listed(root):
    hashes = set()
    for line in (pathlib.Path(root) / HASHES_FILE).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            hashes.add(line)
    return hashes


def on_post_build(config, **kwargs):
    root = pathlib.Path(config["config_file_path"]).parent
    site = pathlib.Path(config["site_dir"])
    listed = _listed(root)

    found = {}
    for page in sorted(site.rglob("*.html")):
        html = page.read_text(encoding="utf-8", errors="replace")
        for m in _SCRIPT.finditer(html):
            if "json" in m.group(1).lower():
                continue
            body = m.group(2)
            if not body.strip():
                continue
            found.setdefault(_sha256(body), page.relative_to(site))
        if _HANDLER.search(html):
            raise PluginError(
                "%s has an inline event handler (on...=); a hash-based CSP cannot allow it"
                % page.relative_to(site)
            )
        if _JS_URL.search(html):
            raise PluginError(
                "%s has a javascript: URL; a hash-based CSP cannot allow it"
                % page.relative_to(site)
            )

    unknown = sorted(set(found) - listed)
    unused = sorted(listed - set(found))
    if unknown:
        raise PluginError(
            "inline script hash not in %s:\n%s\nAdd it to %s and to the script-src of "
            "security-headers-docs.conf on web-ara."
            % (
                HASHES_FILE,
                "\n".join("  %s  (e.g. %s)" % (h, found[h]) for h in unknown),
                HASHES_FILE,
            )
        )
    if unused:
        raise PluginError(
            "hash in %s is used by no page:\n%s\nRemove it from %s and from the script-src "
            "of security-headers-docs.conf on web-ara."
            % (HASHES_FILE, "\n".join("  %s" % h for h in unused), HASHES_FILE)
        )

    print("csp_hashes: %d inline script hash(es), all listed" % len(found))
