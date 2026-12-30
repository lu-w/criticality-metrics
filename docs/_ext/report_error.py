"""Shows a link for reporting errors at the end of each page.

The link opens a new GitHub issue at the address given by "report_error_url" in "conf.py".
The title of the issue is prefilled with the title of the page.
"""

from html import escape
from urllib.parse import urlencode


def add_link(app, pagename, templatename, context, doctree):
    # Only pages with a source file, so not the search page and the index.
    if doctree is None or "body" not in context:
        return
    # Pages with a formula in their heading have a plain title for the browser.
    title = doctree.get("title") or app.env.titles[pagename].astext()
    url = app.config.report_error_url + "?" + urlencode({"title": title + ": "})
    context["body"] += '<p class="page-report-error"><a href="{}">Report an error on this page</a></p>'.format(escape(url))


def setup(app):
    app.add_config_value("report_error_url", "", "html")
    app.connect("html-page-context", add_link)
    app.add_css_file("report-error.css")
    return {"parallel_read_safe": True, "parallel_write_safe": True}
