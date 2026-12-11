# SpecLess Sphinx website

This independent documentation branch preserves the original gh-pages
design and does not modify main.

Build from the repository root with Python 3.11:

    python -m pip install . -r website/requirements.txt
    python -m sphinx -b html -W --keep-going website website/_build/html

The PyData Sphinx Theme, sphinx-design and sphinx-copybutton are installed
from PyPI, not imitated. The build workflow publishes generated HTML to
the separate pydata-pages branch. To activate the first deployment,
choose Settings > Pages > Deploy from a branch > pydata-pages > /(root).
Subsequent GITHUB_TOKEN pushes do not automatically trigger a branch-based
Pages build, so a human-initiated update or an Actions-based deployment
workflow is needed for subsequent public releases.

The HTML artifact is also retained by the build workflow for inspection.
