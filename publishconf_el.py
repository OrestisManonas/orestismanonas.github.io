# Settings for the live GREEK site. Used by the GitHub Actions deploy.
# Must run AFTER the English build (which empties the output folder first).
import os
import sys

sys.path.append(os.curdir)
from pelicanconf_el import *  # noqa: E402,F403

ROOT_URL = os.environ.get("SITEURL", "")
SITEURL = ROOT_URL + "/el"
OTHER_LANG_URL = ROOT_URL
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"
