"""Provides the ``property-table`` directive.

It builds a table with one row per metric and one column per property. All cells
are copied from the "Properties" sections of the metric pages on every build, so
the table never has to be edited by hand:

* The metrics are the pages listed in the toctrees of the title page, in that order.
* The columns are the headings below "Properties", in order of first appearance.

A property that is missing on a metric page yields a build warning and an empty cell.

Validity texts are shortened to their first sentence, followed by a link to the full text.

Above the table, the metrics can be filtered. The groups of each filter are derived from
the texts of the metric pages, see FILTERS. A text that fits no group yields a build warning.
"""

import re
from html import escape

from docutils import nodes
from sphinx.transforms.post_transforms import SphinxPostTransform
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective

logger = logging.getLogger(__name__)

PROPERTIES_TITLE = "Properties"
SHORTENED_PROPERTY = "Validity"

# The end of a sentence, but not of an abbreviation such as in "e.g. TTC".
SENTENCE_END = re.compile(r"(?<!e\.g)(?<!i\.e)(?<!w\.r\.t)(?<!cf)(?<!resp)(?<!al)\.(?=\s+[A-Z])")

# Each filter has a name, a label, a property, and its groups. A group has a name, a label,
# and a pattern that is searched in the text of the property. A metric can be in several groups.
# A group without a label is not offered as an option.
FILTERS = [
    ("runtime", "Run-time capability", "Run-time capability", [
        ("yes", "Yes", r"^Yes(?!, (but|with))"),
        ("restricted", "With restrictions", r"^(Yes, (but|with)|Depends|Theoretically)"),
        ("no", "No", r"^No"),
    ]),
    ("scenario", "Scenario type", "Scenario type", [
        ("following", "Car following", r"[Cc]ar following"),
        ("conflict-area", "Conflict area", r"conflict area"),
        # BTN and STN refer to the required acceleration, which has this scenario type.
        ("intersecting", "Intersecting predicted paths", r"^(Intersecting|Same as)"),
        ("overlapping", "Overlapping predicted trajectories", r"^Overlapping"),
        ("crossing", "Pedestrian crossing", r"pedestrian crossing"),
        ("any", "Any scenario", r"^Any( scenario)?(,|$)"),
        ("other", "Other", r"^(Depends|Mainly|Mostly|RSS|Any (involving|for whose|scenario for))"),
    ]),
    ("prediction", "Prediction model", "Prediction model", [
        ("none", "None", r"^None"),
        # Delta-v has no prediction model if used a-posteriori, and one otherwise.
        ("yes", "Yes", r"^(?!None)|Otherwise:"),
    ]),
    ("mode", "Time mode", "Prediction model", [
        # PRI refers to the TTZ, which has linear time.
        ("linear", "Linear time", r"(?<!e\.g\. )[Ll]inear time|^Same as TTZ"),
        ("branching", "Branching time", r"[Bb]ranching time"),
        ("depends", "Depends on another metric", r"Depends on (the underlying metric, e\.g\.|prediction model)"),
        # Not offered, as the filter for the prediction model already covers it.
        ("none", None, r"^None"),
    ]),
]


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


def text_of(section):
    """The text of a section and its subsections in one line, without the section's title."""
    parts = [child.astext() for child in section.children if not isinstance(child, nodes.title)]
    return " ".join(" ".join(parts).split())


def shorten(cell):
    """Cuts a cell after its first sentence. Returns whether anything was removed."""
    first = cell[0]
    removed = len(cell) > 1
    del cell[1:]
    if not isinstance(first, nodes.paragraph):
        return removed
    for position, child in enumerate(first.children):
        end = SENTENCE_END.search(child) if isinstance(child, nodes.Text) else None
        if end:
            kept = first.children[:position] + [nodes.Text(child[:end.end()])]
            first.clear()
            first.extend(kept)
            return True
    return removed


def title_of(section):
    return section.next_node(nodes.title)


class PropertyTableTransform(SphinxPostTransform):
    # Runs before Sphinx resolves references (priority 10), so that citations and
    # links in the copied cells are resolved relative to the page with the table.
    default_priority = 5

    def run(self, **kwargs):
        for placeholder in list(self.document.findall(property_table)):
            if self.app.builder.format == "html":
                placeholder.replace_self([self.build_filters(), self.build_table()])
            else:
                text = "This table is only available in the online version."
                placeholder.replace_self(nodes.paragraph("", text))

    def build_filters(self):
        """The filters are hidden until the script takes over, as they need JavaScript."""
        html = ['<form class="property-filters" hidden>']
        for name, label, _, groups in FILTERS:
            html.append('<label>{} <select name="{}">'.format(escape(label), name))
            html.append('<option value="">All</option>')
            for group, group_label, _ in groups:
                if group_label is None:
                    continue
                html.append('<option value="{}-{}">{}</option>'.format(name, group, escape(group_label)))
            html.append("</select></label>")
        html.append('<button type="reset">Reset</button> <output></output></form>')
        return nodes.raw("", "\n".join(html), format="html")

    def groups_of(self, docname, properties):
        """The groups of a metric in all filters, as class names for its table row."""
        texts = {title_of(prop).astext(): text_of(prop) for prop in subsections(properties)}
        names = []
        for name, _, prop, groups in FILTERS:
            found = [name + "-" + group for group, _, pattern in groups if re.search(pattern, texts.get(prop, ""))]
            if not found:
                logger.warning("property '%s' fits no filter group", prop, location=docname)
            names += found
        return names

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
            groups = self.groups_of(docname, properties)
            metrics.append((docname, self.metric_cell(docname, page, properties), cells, groups))

        header = nodes.row("", *[self.entry([nodes.paragraph("", name)]) for name in ["Metric"] + columns])
        body = nodes.tbody()
        for docname, metric, cells, groups in metrics:
            row = nodes.row("", self.entry(metric), classes=groups)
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
        if title_of(prop).astext() == SHORTENED_PROPERTY and cell and shorten(cell):
            uri = self.app.builder.get_relative_uri(self.env.docname, docname) + "#" + prop["ids"][0]
            more = nodes.reference("", "more", internal=True, refuri=uri)
            cell[0] += [nodes.Text(" ("), more, nodes.Text(")")]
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
    app.add_js_file("property-table.js", loading_method="defer")
    return {"parallel_read_safe": True, "parallel_write_safe": True}
