import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "_ext"))

project = "Criticality Metrics"
author = "Lukas Westhofen et al."

extensions = ["author_list", "last_updated", "property_table", "linked_figure", "report_error", "citation"]

html_theme = "furo"
html_title = "Criticality Metrics"
html_static_path = ["_static"]
html_css_files = ["info-boxes.css"]
# The BibTeX files are copied to the root folder of the website
html_extra_path = ["_citation"]

repository_url = "https://github.com/lu-w/criticality-metrics"

# The "Report an error" links open a new issue here
report_error_url = repository_url + "/issues/new"
