# Settings for the live ENGLISH site. Used by the GitHub Actions deploy.
import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: E402,F403

# Set by the deploy workflow, e.g. https://orestismanonas.github.io
ROOT_URL = os.environ.get("SITEURL", "")
SITEURL = ROOT_URL
OTHER_LANG_URL = ROOT_URL + "/el"
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"
DELETE_OUTPUT_DIRECTORY = True
