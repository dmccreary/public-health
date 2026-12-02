"""MkDocs-only hook: warn when this book is previewed with `mkdocs serve`.

This book is built and deployed with Zensical (see AGENTS.md / mkdocs.yml).
MkDocs and Zensical disagree on how they rewrite relative paths in raw HTML
<img>/<iframe> tags on a "flat" page (any page whose source file isn't named
index.md): MkDocs does not rewrite them at all, while Zensical adds one
compensating `../` to account for the extra directory level `use_directory_urls`
gives a flat page's built URL. The mascot-admonition <img> tags in about.md
and learning-graph/mascot-test.md are written for Zensical's rewrite (one
fewer `../` than a human would expect) -- correct once Zensical's site
deploys, but rendered one level too shallow under `mkdocs serve`/`mkdocs
build`, so those mascot images 404 in this preview only.

Zensical does not run `hooks:` from mkdocs.yml, so this only ever runs under
MkDocs. The warning is emitted for `serve` only, never for `build`, so that
`mkdocs build --strict` (the authoritative check) still passes cleanly.
"""

import logging
import sys

log = logging.getLogger("mkdocs.hooks.serve-warning")

# One logical line per sentence group, no manual padding: in a terminal MkDocs'
# log formatter wraps each line to the window width and indents continuation
# lines itself, so hand-aligned text would end up double-indented.
MESSAGE = (
    "You are running `mkdocs serve`, but this book is built and deployed with "
    "Zensical.\n"
    "MkDocs renders it differently: raw <img>/<iframe> tags on a flat "
    "(non-index.md) page are written for Zensical's extra path-rewrite, so "
    "the mascot images on about.md and learning-graph/mascot-test.md appear "
    "broken in this preview only.\n"
    "Use `zensical serve` from the `zensical` conda env instead (see AGENTS.md)."
)


def _subcommand():
    """The mkdocs subcommand actually typed: the first non-option argument."""
    return next((arg for arg in sys.argv[1:] if not arg.startswith("-")), None)


def on_startup(command, dirty):
    # `mkdocs serve --clean` reports command == "build", so also check argv.
    if command == "serve" or _subcommand() == "serve":
        log.warning(MESSAGE)
