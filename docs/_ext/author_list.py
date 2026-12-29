"""Shows the authors of the website below the title of the start page.

The names are taken from the Git history on every build, so the list never has to be
edited by hand. Authors with more commits come first, and authors with equally many
commits are sorted by last name. Merge commits, bots, and co-authors do not count.

If someone commits under several names, or under a user name, the ".mailmap" file in the
root folder of the repository maps these to the name to show.
"""

import subprocess
from html import escape

from last_updated import git
from sphinx.util import logging

logger = logging.getLogger(__name__)


def read_authors(folder):
    """The names of all commit authors, sorted by descending number of commits."""
    commits = {}
    for line in git(folder, "shortlog", "--summary", "--no-merges", "HEAD").splitlines():
        count, name = line.strip().split("\t")
        if not name.endswith("[bot]"):
            commits[name] = int(count)
    return sorted(commits, key=lambda name: (-commits[name], name.split()[-1], name))


def update_authors(app, env, added, changed, removed):
    """Collects the authors and has the start page rebuilt if they differ from the last build."""
    try:
        authors = read_authors(app.srcdir)
    except (OSError, subprocess.CalledProcessError) as error:
        logger.warning("could not read the authors from the Git history: %s", error)
        authors = []

    previous = getattr(env, "website_authors", [])
    env.website_authors = authors
    return [app.config.root_doc] if authors != previous else []


def add_authors(app, pagename, templatename, context, doctree):
    authors = getattr(app.env, "website_authors", [])
    if pagename != app.config.root_doc or not authors or "body" not in context:
        return
    line = '<p class="page-authors">{}</p>'.format(escape(", ".join(authors)))
    context["body"] = context["body"].replace("</h1>", "</h1>\n" + line, 1)


def setup(app):
    app.connect("env-get-outdated", update_authors)
    # Runs after the "last_updated" extension, so that the authors end up above the date.
    app.connect("html-page-context", add_authors, priority=600)
    app.add_css_file("author-list.css")
    return {"parallel_read_safe": True, "parallel_write_safe": True}
