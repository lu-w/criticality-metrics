"""Provides the ``property-table`` directive.

It builds a table with one row per metric and one column per property. All cells
are copied from the "Properties" sections of the metric pages on every build, so
the table never has to be edited by hand:

* The metrics are the pages listed in the toctrees of the title page, in that order.
* The columns are the headings below "Properties", in order of first appearance.

A property that is missing on a metric page yields a build warning and an empty cell.
"""

from docutils import nodes
from sphinx.transforms.post_transforms import SphinxPostTransform
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective

logger = logging.getLogger(__name__)

PROPERTIES_TITLE = "Properties"


class property_table(nodes.General, nodes.Element):
    """Placeholder that is replaced by the table when a page is written."""


class PropertyTableDirective(SphinxDirective):
    def run(self):
        # The table depends on all metric pages, so never reuse a cached version.
        self.env.note_reread()
        # Sphinx loads MathJax only on pages that contain math when they are read.
        # The cells are filled in later, hence the empty formula in the placeholder.
        return [property_table("", nodes.math("", ""))]


def subsections(section):
    return [child for child in section.children if isinstance(child, nodes.section)]


def content(section):
    """Everything in a section except for its title and its subsections."""
    skipped = (nodes.title, nodes.section, nodes.comment)
    return [child for child in section.children if not isinstance(child, skipped)]


def title_of(section):
    return section.next_node(nodes.title)


class PropertyTableTransform(SphinxPostTransform):
    # Runs before Sphinx resolves references (priority 10), so that citations and
    # links in the copied cells are resolved relative to the page with the table.
    default_priority = 5

    def run(self, **kwargs):
        for placeholder in list(self.document.findall(property_table)):
            if self.app.builder.format == "html":
                placeholder.replace_self(self.build_table())
            else:
                text = "This table is only available in the online version."
                placeholder.replace_self(nodes.paragraph("", text))

    def build_table(self):
        columns = []
        metrics = []
        for docname, page, properties in self.metric_pages():
            cells = {}
            for prop in subsections(properties):
                name = title_of(prop).astext()
                cells[name] = self.property_cell(docname, prop)
                if name not in columns:
                    columns.append(name)
            metrics.append((docname, self.metric_cell(docname, page, properties), cells))

        header = nodes.row("", *[self.entry([nodes.paragraph("", name)]) for name in ["Metric"] + columns])
        body = nodes.tbody()
        for docname, metric, cells in metrics:
            row = nodes.row("", self.entry(metric))
            for name in columns:
                if not cells.get(name):
                    logger.warning("property '%s' is missing or empty", name, location=docname)
                row += self.entry(cells.get(name, []))
            body += row

        group = nodes.tgroup("", cols=len(columns) + 1)
        group += [nodes.colspec("", colwidth=1) for _ in range(len(columns) + 1)]
        group += [nodes.thead("", header), body]
        return nodes.table("", group, classes=["property-table"])

    def metric_pages(self):
        """Yields all pages in the title page's toctrees that have a "Properties" section."""
        env = self.env
        for docname in env.toctree_includes.get(self.config.root_doc, []):
            if docname not in env.found_docs:
                continue
            page = env.get_doctree(docname).next_node(nodes.section)
            for section in subsections(page) if page else []:
                if title_of(section).astext() == PROPERTIES_TITLE:
                    yield docname, page, section
                    break
            else:
                if "-scale/" in docname:
                    logger.warning("no section '%s' found", PROPERTIES_TITLE, location=docname)

    def metric_cell(self, docname, page, properties):
        """The metric's name as a link, and any remark that precedes its properties."""
        uri = self.app.builder.get_relative_uri(self.env.docname, docname)
        name = self.copy(docname, title_of(page).children)
        cell = [nodes.paragraph("", "", nodes.reference("", "", *name, internal=True, refuri=uri))]
        for child in content(properties):
            remark = child.children if isinstance(child, nodes.Admonition) else [child]
            cell += self.copy(docname, remark)
        return cell

    def property_cell(self, docname, prop):
        """The text of a property, followed by its labeled subsections, such as the time window."""
        cell = self.copy(docname, content(prop))
        for sub in subsections(prop):
            label = nodes.strong("", title_of(sub).astext() + ": ")
            parts = self.copy(docname, content(sub))
            if parts and isinstance(parts[0], nodes.paragraph):
                parts[0].insert(0, label)
            else:
                parts.insert(0, nodes.paragraph("", "", label))
            cell += parts
        return cell

    def copy(self, docname, children):
        copies = [child.deepcopy() for child in children]
        for copied in copies:
            for node in copied.findall(nodes.Element):
                # The originals keep their anchors. Copies would only duplicate them.
                node["ids"] = []
                if "refdoc" in node:
                    if node.get("reftype") == "doc" and not node["reftarget"].startswith("/"):
                        folder = docname.rpartition("/")[0]
                        node["reftarget"] = "/" + folder + "/" + node["reftarget"]
                    node["refdoc"] = self.env.docname
        return copies

    @staticmethod
    def entry(children):
        return nodes.entry("", *children)


def setup(app):
    app.add_node(property_table)
    app.add_directive("property-table", PropertyTableDirective)
    app.add_post_transform(PropertyTableTransform)
    app.add_css_file("property-table.css")
    return {"parallel_read_safe": True, "parallel_write_safe": True}
