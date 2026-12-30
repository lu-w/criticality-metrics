"""Provides the ``linked-figure`` directive.

It puts an SVG file directly into the page, so that the links in the figure work and
its colors follow the light and dark theme. The content of the directive is the caption::

    .. linked-figure:: _figures/example.svg
      :alt: A description for screen readers

      The caption.

A link to "page:time-scale/TTC" in the SVG file leads to that page of the website.
A link to a page that does not exist yields a build warning.

Outputs other than HTML, such as the PDF, leave out the figure.
"""

import re
from html import escape

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective

logger = logging.getLogger(__name__)

PAGE_LINK = re.compile(r"""href=(["'])page:(.*?)\1""")


class linked_svg(nodes.General, nodes.Element):
    """The SVG file, whose links are resolved when a page is written."""


class linked_figure(nodes.General, nodes.Element):
    """The SVG file together with its caption."""


class LinkedFigureDirective(SphinxDirective):
    required_arguments = 1
    has_content = True
    option_spec = {"alt": directives.unchanged_required}

    def run(self):
        relative_path, path = self.env.relfn2path(self.arguments[0])
        self.env.note_dependency(relative_path)
        try:
            with open(path, encoding="utf-8") as file:
                svg = file.read()
        except OSError as error:
            raise self.error("cannot read the figure: {}".format(error))

        image = linked_svg("", svg=svg[svg.index("<svg"):], alt=self.options.get("alt", ""))
        self.set_source_info(image)
        figure = linked_figure("", image)
        caption = nodes.caption()
        self.state.nested_parse(self.content, self.content_offset, caption)
        figure += caption
        return [figure]


def visit_figure(self, node):
    self.body.append(self.starttag(node, "figure", CLASS="linked-figure"))


def depart_figure(self, node):
    self.body.append("</figure>\n")


def visit_svg(self, node):
    def resolve(match):
        page = match.group(2)
        if page not in self.builder.env.found_docs:
            logger.warning("the figure links to the unknown page %r", page, location=node)
        uri = self.builder.get_relative_uri(self.builder.current_docname, page)
        return 'href="{}"'.format(escape(uri))

    svg = PAGE_LINK.sub(resolve, node["svg"])
    svg = svg.replace("<svg", '<svg role="group" aria-label="{}"'.format(escape(node["alt"])), 1)
    self.body.append('<div class="linked-figure-scroll">{}</div>\n'.format(svg))
    raise nodes.SkipNode


def skip(self, node):
    raise nodes.SkipNode


def setup(app):
    others = {builder: (skip, None) for builder in ("latex", "text", "man", "texinfo")}
    app.add_node(linked_figure, html=(visit_figure, depart_figure), **others)
    app.add_node(linked_svg, html=(visit_svg, None), **others)
    app.add_directive("linked-figure", LinkedFigureDirective)
    app.add_css_file("linked-figure.css")
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
