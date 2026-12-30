import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "_ext"))

project = "Criticality Metrics"
author = "Lukas Westhofen et al."

extensions = ["author_list", "last_updated", "linked_figure", "property_table"]

html_theme = "furo"
html_title = "Criticality Metrics"
html_static_path = ["_static"]
