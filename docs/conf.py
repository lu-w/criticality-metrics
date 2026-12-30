import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "_ext"))

project = "Criticality Metrics"
author = "Lukas Westhofen et al."

extensions = ["author_list", "last_updated", "property_table", "linked_figure", "report_error"]

html_theme = "furo"
html_title = "Criticality Metrics"
html_static_path = ["_static"]

# The "Report an error" links open a new issue here
report_error_url = "https://github.com/lu-w/criticality-metrics/issues/new"
