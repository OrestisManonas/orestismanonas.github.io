# Settings for local development. Run: pelican -lr
AUTHOR = "Orestis Manonas"
SITENAME = "Orestis' Blog"
SITESUBTITLE = "I write about what I learn while building things."
SITEURL = ""

PATH = "content"
THEME = "theme"
TIMEZONE = "Europe/Athens"
DEFAULT_LANG = "en"
DEFAULT_DATE_FORMAT = "%d %b %Y"

ARTICLE_PATHS = ["posts"]
PAGE_PATHS = ["pages"]
STATIC_PATHS = ["images"]

# Clean URLs: /posts/my-first-post/ and /about/
ARTICLE_URL = "posts/{slug}/"
ARTICLE_SAVE_AS = "posts/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

# Keep the site small: only the home page, posts and pages
DIRECT_TEMPLATES = ["index"]
TAG_SAVE_AS = TAGS_SAVE_AS = ""
CATEGORY_SAVE_AS = CATEGORIES_SAVE_AS = ""
AUTHOR_SAVE_AS = AUTHORS_SAVE_AS = ""
DEFAULT_PAGINATION = False

# Shown in the header / footer
SOCIAL = (
    ("GitHub", "https://github.com/OrestisManonas"),
)

# No feeds while developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
