"""Offers BibTeX files for the "How to cite" section of the start page.

The role :bibtex:`name.bib` shows a link that downloads a BibTeX file:

* The files in the "_citation" folder are written by hand and copied to the website.
* "criticality-metrics.bib" cites the website itself. It is written on every build, with
  the authors, the date, and the commit taken from the Git history, so that it always
  describes the version that is online.
"""

import subprocess
from datetime import date
from html import escape
from pathlib import Path

from author_list import read_authors
from babel.dates import format_date
from docutils import nodes
from last_updated import git
from sphinx.util import logging

logger = logging.getLogger(__name__)

WEBSITE_FILE = "criticality-metrics.bib"

WEBSITE_ENTRY = r"""@misc{{CriticalityMetricsWebsite,
  author       = {{{authors}}},
  title        = {{Criticality Metrics for Automated Vehicles}},
  year         = {{{year}}},
  howpublished = {{\url{{http://purl.org/criticality-metrics}}}},
  note         = {{Version of {day}, commit \href{{{repository}/tree/{commit}}}{{{short_commit}}}}}
}}
"""


def bibtex_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    link = '<a class="reference download internal" href="{}" download>Download BibTeX</a>'.format(escape(text))
    return [nodes.raw(rawtext, link, format="html")], []


def last_name_first(name):
    first, _, last = name.rpartition(" ")
    return "{}, {}".format(last, first) if first else last


def write_website_entry(app, exception):
    if exception or app.builder.format != "html":
        return
    try:
        authors = read_authors(app.srcdir)
        commit, day = git(app.srcdir, "log", "-1", "--format=%H %ad", "--date=short").split()
    except (OSError, subprocess.CalledProcessError) as error:
        logger.warning("could not write the BibTeX file of the website: %s", error)
        return
    day = date(*map(int, day.split("-")))
    entry = WEBSITE_ENTRY.format(
        authors=" and ".join(map(last_name_first, authors)),
        year=day.year,
        day=format_date(day, "d MMMM yyyy", locale="en"),
        repository=app.config.repository_url,
        commit=commit,
        short_commit=commit[:7],
    )
    (Path(app.outdir) / WEBSITE_FILE).write_text(entry, encoding="utf-8")


def setup(app):
    app.add_config_value("repository_url", "", "html")
    app.add_role("bibtex", bibtex_role)
    app.connect("build-finished", write_website_entry)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
