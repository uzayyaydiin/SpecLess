"""Sphinx configuration for the SpecLess scientific documentation."""
from importlib.metadata import version as package_version

project = "SpecLess"
author = "Uzay Aydın"
copyright = "2026, Uzay Aydın"
release = package_version("specless-astro")
version = ".".join(release.split(".")[:2])
language = "en"
root_doc = "index"
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.mathjax",
    "sphinx.ext.viewcode",
    "sphinx_design",
    "sphinx_copybutton",
]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "README.md"]
autodoc_member_order = "bysource"
autodoc_typehints = "description"
html_theme = "pydata_sphinx_theme"
html_title = f"SpecLess {release}"
html_static_path = ["_static"]
html_css_files = ["specless.css"]
html_baseurl = "https://uzayyaydiin.github.io/SpecLess/"
html_favicon = "_static/favicon.svg"
html_show_sourcelink = False
html_theme_options = {
    "logo": {"text": "SpecLess"},
    "navbar_start": ["navbar-logo"],
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "navbar_persistent": ["search-button"],
    "header_links_before_dropdown": 5,
    "show_nav_level": 2,
    "show_toc_level": 2,
    "icon_links": [
        {"name": "GitHub", "url": "https://github.com/uzayyaydiin/SpecLess", "icon": "fa-brands fa-github"},
        {"name": "PyPI", "url": "https://pypi.org/project/specless-astro/", "icon": "fa-solid fa-box"},
    ],
    "footer_start": ["copyright"],
    "footer_end": ["sphinx-version", "theme-version"],
}
html_sidebars = {"index": []}
