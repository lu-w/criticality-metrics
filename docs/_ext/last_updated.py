"""Shows a "Last updated on" line below the title of the start page and the metric pages.

The dates are taken from the Git history on every build, so they never have to be
edited by hand:

* The start page shows the last commit that changed anything in the documentation folder.
* A metric page shows the last commit that changed this page. Commits listed in
  ".git-blame-ignore-revs" are skipped, so that pure formatting changes do not count
  as an update of the metric.

Changes that are not committed yet do not affect the dates.
"""

import subprocess
from datetime import date
from pathlib import Path, PurePath

from babel.dates import format_date
from sphinx.util import logging

logger = logging.getLogger(__name__)

IGNORED_COMMITS_FILE = ".git-blame-ignore-revs"


def git(folder, *args):
    command = ["git", "-c", "core.quotePath=false", *args]
    result = subprocess.run(command, cwd=str(folder), check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.decode("utf-8").strip()


def read_commits(path):
    """The commit hashes in a file with one hash per line and optional # comments."""
    if not path.is_file():
        return set()
    lines = [line.partition("#")[0].strip() for line in path.read_text(encoding="utf-8").splitlines()]
    return {line for line in lines if line}


def read_history(folder):
    """Returns the date of the last commit and the last relevant date of each file in a folder."""
    root = Path(git(folder, "rev-parse", "--show-toplevel"))
    ignored = read_commits(root / IGNORED_COMMITS_FILE)
    # In an incomplete clone, the oldest commit seems to have created all files.
    cut_off = read_commits(Path(folder) / git(folder, "rev-parse", "--git-path", "shallow"))
    if cut_off:
        logger.warning("the Git history is incomplete, so some pages may lack their last update")

    latest = None
    files = {}
    only_ignored = {}
    log = git(folder, "log", "--format=%x00%H %ad", "--date=short", "--name-only", "--relative", "--", ".")
    for commit in log.split("\0")[1:]:
        header, *names = commit.splitlines()
        sha, day = header.split()
        if sha in cut_off:
            continue
        latest = latest or day
        for name in filter(None, names):
            (only_ignored if sha in ignored else files).setdefault(name, day)
    return latest, {**only_ignored, **files}


def update_dates(app, env, added, changed, removed):
    """Collects the dates and has all pages rebuilt whose date differs from the last build."""
    try:
        latest, files = read_history(app.srcdir)
    except (OSError, subprocess.CalledProcessError) as error:
        logger.warning("could not read the last updates from the Git history: %s", error)
        latest, files = None, {}

    dates = {app.config.root_doc: latest}
    for docname in env.found_docs:
        if "-scale/" in docname:
            dates[docname] = files.get(PurePath(env.doc2path(docname, False)).as_posix())

    previous = getattr(env, "last_updated", {})
    env.last_updated = dates
    return [docname for docname in dates if dates[docname] != previous.get(docname)]


def add_date(app, pagename, templatename, context, doctree):
    day = getattr(app.env, "last_updated", {}).get(pagename)
    if not day or "body" not in context:
        return
    label = "Website last updated on" if pagename == app.config.root_doc else "Last updated on"
    text = format_date(date(*map(int, day.split("-"))), "d MMMM yyyy", locale="en")
    line = '<p class="page-last-updated">{} <time datetime="{}">{}</time></p>'.format(label, day, text)
    context["body"] = context["body"].replace("</h1>", "</h1>\n" + line, 1)


def setup(app):
    app.connect("env-get-outdated", update_dates)
    app.connect("html-page-context", add_date)
    app.add_css_file("last-updated.css")
    return {"parallel_read_safe": True, "parallel_write_safe": True}
