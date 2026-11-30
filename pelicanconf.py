# Settings for local development. Run: pelican -lr
AUTHOR = "Orestis Manonas"
SITENAME = "Orestis Manonas"
SITESUBTITLE = "Aspiring software developer focused on AI & data. I build things and write about what I learn."
SITEURL = ""

PATH = "content"
THEME = "theme"
TIMEZONE = "Europe/Athens"
DEFAULT_LANG = "en"
DEFAULT_DATE_FORMAT = "%d %b %Y"

ARTICLE_PATHS = ["posts"]
PAGE_PATHS = ["pages"]
STATIC_PATHS = ["images", "files"]

# Clean URLs: /posts/my-first-post/, /about/, /projects/, /blog/
ARTICLE_URL = "posts/{slug}/"
ARTICLE_SAVE_AS = "posts/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

# Home page + a Blog page listing every post
DIRECT_TEMPLATES = ["index", "blog"]
BLOG_SAVE_AS = "blog/index.html"
TAG_SAVE_AS = TAGS_SAVE_AS = ""
CATEGORY_SAVE_AS = CATEGORIES_SAVE_AS = ""
AUTHOR_SAVE_AS = AUTHORS_SAVE_AS = ""
DEFAULT_PAGINATION = False

# How many posts / projects the home page shows
HOME_POSTS = 5
HOME_PROJECTS = 3

# Menu at the top of every page
MENU = (
    ("Blog", "blog/"),
    ("Projects", "projects/"),
    ("About", "about/"),
)

# Shown in the footer
SOCIAL = (
    ("GitHub", "https://github.com/OrestisManonas"),
)

# Your CV: put the PDF in content/files/ and set the name here, e.g. "cv.pdf"
CV_FILE = None

# Your projects, newest first. Each one is a card on the Projects page.
# "repo" and "demo" are optional - leave them out if there isn't one.
PROJECTS = [
    {
        "name": "Personal website & blog",
        "description": "This site. A static blog built with Pelican, a custom HTML/CSS theme "
                       "with dark mode, and automatic deploys to GitHub Pages with GitHub Actions.",
        "tech": ["Python", "Pelican", "HTML", "CSS", "GitHub Actions"],
        "repo": "https://github.com/OrestisManonas/orestismanonas.github.io",
        "demo": "https://orestismanonas.github.io",
    },
    # {
    #     "name": "Next project",
    #     "description": "What it does and what you learned building it.",
    #     "tech": ["Python"],
    #     "repo": "https://github.com/OrestisManonas/next-project",
    # },
]

# No feeds while developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
