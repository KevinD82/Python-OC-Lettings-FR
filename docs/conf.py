"""Configuration de la documentation Sphinx, indépendante de Django."""

import os

project = "Orange County Lettings"
author = "Kevin Delcroix"
language = "fr"
master_doc = "index"
extensions = []
exclude_patterns = ["_build"]
html_theme = "sphinx_rtd_theme"
html_title = "Orange County Lettings — Documentation"
html_baseurl = os.getenv("READTHEDOCS_CANONICAL_URL", "")
