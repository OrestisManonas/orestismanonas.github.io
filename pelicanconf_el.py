# Settings for the GREEK site during local development.
# Starts from the English settings and only changes what is different.
import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: E402,F403

LANG = "el"
OTHER_LANG = "en"
DEFAULT_LANG = LANG

AUTHOR = "Ορέστης Μανώνας"
SITENAME = "Ορέστης Μανώνας"
SITESUBTITLE = "Επίδοξος software developer με έμφαση στην τεχνητή νοημοσύνη και τα δεδομένα. Φτιάχνω πράγματα και γράφω για όσα μαθαίνω."

SITEURL = ROOT_URL + "/el"
OTHER_LANG_URL = ROOT_URL
OUTPUT_PATH = "output/el"

ARTICLE_PATHS = [f"{LANG}/posts"]
PAGE_PATHS = [f"{LANG}/pages", f"{LANG}/projects"]

# The Greek site offers the Greek CV
CV_FILE = "orestis-manonas-cv-el.pdf"

# Dates like 02/12/2026 (month names would need a Greek locale on the server)
DEFAULT_DATE_FORMAT = "%d/%m/%Y"

# The CSS is already copied by the English build, so don't copy it twice
THEME_STATIC_PATHS = []

T = {
    "greeting": "Γεια, είμαι ο Ορέστης Μανώνας.",
    "blog": "Blog",
    "projects": "Έργα",
    "about": "Σχετικά",
    "see_projects": "Δείτε τα έργα μου",
    "download_cv": "Λήψη βιογραφικού",
    "latest_posts": "Πρόσφατες αναρτήσεις",
    "all_posts": "Όλες οι αναρτήσεις →",
    "all_projects": "Όλα τα έργα →",
    "back_to_posts": "← Όλες οι αναρτήσεις",
    "code": "Κώδικας",
    "live": "Ζωντανά",
    "details": "Περισσότερα",
    "min_read": "λεπτά ανάγνωσης",
    "read_post": "Διάβασέ το",
    "no_posts": "Δεν υπάρχουν ακόμα αναρτήσεις στα ελληνικά.",
    "menu": "Μενού",
    "toggle_theme": "Εναλλαγή σκοτεινής λειτουργίας",
    "switch_label": "EN",
    "switch_title": "English",
}

OTHER_LANG_PATHS = existing_paths(OTHER_LANG)  # noqa: F405
