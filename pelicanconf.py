# Settings for the ENGLISH site (the main one) during local development.
# The Greek site reuses everything here and overrides a few things in pelicanconf_el.py.
# Run both with: make dev
from pathlib import Path

LANG = "en"
OTHER_LANG = "el"

AUTHOR = "Orestis Manonas"
SITENAME = "Orestis Manonas"
SITESUBTITLE = "Aspiring software developer focused on AI & data. I build things and write about what I learn."

# ROOT_URL is the address of the whole site; SITEURL is where *this language* lives.
# English is at the root, Greek is at ROOT_URL/el
ROOT_URL = ""
SITEURL = ROOT_URL
OTHER_LANG_URL = ROOT_URL + "/el"

PATH = "content"
READERS = {"rst": None}  # we only write Markdown
THEME = "theme"
TIMEZONE = "Europe/Athens"
DEFAULT_LANG = LANG
DEFAULT_DATE_FORMAT = "%d %b %Y"

# Each language has its own folder: content/en/... and content/el/...
ARTICLE_PATHS = [f"{LANG}/posts"]
PAGE_PATHS = [f"{LANG}/pages", f"{LANG}/projects"]  # projects/ = one detailed page per project
STATIC_PATHS = ["images", "files"]

# URLs come from the FILE NAME (not the title), so content/en/pages/about.md and
# content/el/pages/about.md become /about/ and /el/about/ - that's how the
# language switch finds the matching page.
SLUGIFY_SOURCE = "basename"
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

# Every piece of text that the theme shows (menus, buttons, headings).
# pelicanconf_el.py has the Greek version of this.
T = {
    "greeting": "Hi, I'm Orestis Manonas.",
    "blog": "Blog",
    "projects": "Projects",
    "about": "About",
    "see_projects": "See my projects",
    "download_cv": "Download CV",
    "latest_posts": "Latest posts",
    "all_posts": "All posts →",
    "all_projects": "All projects →",
    "back_to_posts": "← All posts",
    "code": "Code",
    "live": "Live",
    "details": "Read more",
    "min_read": "min read",
    "read_post": "Read post",
    "no_posts": "No posts yet.",
    "menu": "Menu",
    "toggle_theme": "Toggle dark mode",
    "switch_label": "ΕΛ",
    "switch_title": "Ελληνικά",
}

# Menu at the top of every page: (key in T, link)
MENU = (
    ("blog", "blog/"),
    ("projects", "projects/"),
    ("about", "about/"),
)

# Shown in the footer
SOCIAL = (
    ("GitHub", "https://github.com/OrestisManonas"),
)

# Your CV: put the PDF in content/files/ and set the name here, e.g. "cv.pdf"
CV_FILE = "orestis-manonas-cv-en.pdf"

# Your projects, newest first. Each one is a card on the Projects page.
# "name" and "description" have an English and a Greek version.
# "page" (a detailed write-up on this site), "repo" and "demo" are optional - leave them out if there isn't one.
PROJECTS = [
    {
        "name": {"en": "attack-rag: question answering over MITRE ATT&CK",
                 "el": "attack-rag: απαντήσεις πάνω στο MITRE ATT&CK"},
        "description": {
            "en": "A RAG assistant that answers security questions from MITRE ATT&CK with "
                  "citations, and the evaluation behind it: keyword vs embedding vs hybrid "
                  "search on a hand-checked test set (hybrid: right technique in the top 5 for "
                  "96%), citation checks that catch invented IDs, and an LLM judge validated "
                  "against a human.",
            "el": "Ένας βοηθός RAG που απαντά σε ερωτήσεις ασφάλειας από το MITRE ATT&CK με "
                  "παραπομπές, και η αξιολόγησή του: αναζήτηση με λέξεις-κλειδιά, embeddings και "
                  "υβριδική σε ελεγμένο σύνολο ερωτήσεων (υβριδική: σωστή τεχνική στις 5 πρώτες "
                  "στο 96%), έλεγχοι που εντοπίζουν επινοημένες παραπομπές και LLM κριτής "
                  "επαληθευμένος από άνθρωπο.",
        },
        "tech": ["Python", "RAG", "Embeddings", "Chroma", "BM25", "Ollama", "FastAPI", "Docker"],
        "repo": "https://github.com/OrestisManonas/attack-rag",
        "page": "projects/attack-rag/",
    },
    {
        "name": {"en": "Fine-tuning a small LLM with LoRA",
                 "el": "Fine-tuning ενός μικρού LLM με LoRA"},
        "description": {
            "en": "Can training beat prompting? I fine-tuned a 3B LLM with LoRA on 2,171 CVEs on a "
                  "free Colab GPU (26 minutes) and served it locally with Ollama. Severity macro-F1 "
                  "rose from 0.36 (best prompt) to 0.66, close to the classic baseline (0.73), and "
                  "kept rising with more data.",
            "el": "Μπορεί η εκπαίδευση να νικήσει το prompting; Έκανα fine-tuning με LoRA σε ένα LLM "
                  "3B πάνω σε 2.171 CVE, σε δωρεάν GPU του Colab (26 λεπτά), και το έτρεξα τοπικά με "
                  "Ollama. Το macro-F1 ανέβηκε από 0,36 (καλύτερο prompt) σε 0,66, κοντά στο κλασικό "
                  "baseline (0,73), και συνέχιζε να ανεβαίνει με περισσότερα δεδομένα.",
        },
        "tech": ["Python", "LoRA / QLoRA", "Unsloth", "Hugging Face TRL", "Google Colab", "Ollama"],
        "repo": "https://github.com/OrestisManonas/cve-severity-eval",
        "page": "projects/cve-lora-finetuning/",
    },
    {
        "name": {"en": "CVE severity prediction: LLM vs. classic ML",
                 "el": "Πρόβλεψη σοβαρότητας CVE: LLM έναντι κλασικής μηχανικής μάθησης"},
        "description": {
            "en": "Can an LLM tell how dangerous a vulnerability is from its description? "
                  "I built a leak-free dataset of 2,600 CVEs from the NVD API and compared a local "
                  "3B LLM (3 prompt versions) with a TF-IDF baseline, using confidence intervals "
                  "and a locked test set. The simple baseline won: 0.73 vs 0.36 macro-F1.",
            "el": "Μπορεί ένα LLM να καταλάβει πόσο επικίνδυνη είναι μια ευπάθεια από την περιγραφή "
                  "της; Έφτιαξα ένα καθαρό σύνολο δεδομένων 2.600 CVE από το NVD API και σύγκρινα ένα "
                  "τοπικό LLM 3B (3 εκδοχές prompt) με ένα baseline TF-IDF, με διαστήματα εμπιστοσύνης "
                  "και κλειδωμένο test set. Το απλό baseline κέρδισε: 0,73 έναντι 0,36 macro-F1.",
        },
        "tech": ["Python", "LLMs", "Ollama", "scikit-learn", "NVD API", "pytest"],
        "repo": "https://github.com/OrestisManonas/cve-severity-eval",
        "page": "projects/cve-severity-eval/",
    },
    {
        "name": {"en": "Personal website & blog", "el": "Προσωπική ιστοσελίδα & blog"},
        "description": {
            "en": "This site. A bilingual static site built with Pelican, a custom HTML/CSS theme "
                  "with dark mode, and automatic deploys to GitHub Pages with GitHub Actions.",
            "el": "Αυτή η ιστοσελίδα. Δίγλωσσο στατικό site φτιαγμένο με Pelican, δικό μου θέμα "
                  "σε HTML/CSS με σκοτεινή λειτουργία και αυτόματη δημοσίευση στο GitHub Pages "
                  "μέσω GitHub Actions.",
        },
        "tech": ["Python", "Pelican", "HTML", "CSS", "GitHub Actions"],
        "repo": "https://github.com/OrestisManonas/orestismanonas.github.io",
        "demo": "https://orestismanonas.github.io",
    },
    # {
    #     "name": {"en": "Next project", "el": "Επόμενο έργο"},
    #     "description": {"en": "What it does.", "el": "Τι κάνει."},
    #     "tech": ["Python"],
    #     "repo": "https://github.com/OrestisManonas/next-project",
    # },
]


# --- Language switch -------------------------------------------------------
# Lists which pages exist in a language, so the switch can link straight to the
# translated page, or to the other language's home page if there isn't one.
def existing_paths(lang):
    root = Path(__file__).resolve().parent / "content" / lang
    paths = {"", "blog/"}
    paths |= {f"posts/{f.stem}/" for f in (root / "posts").glob("*.md")}
    paths |= {f"{f.stem}/" for f in (root / "pages").glob("*.md")}
    paths |= {f"projects/{f.stem}/" for f in (root / "projects").glob("*.md")}
    return paths


OTHER_LANG_PATHS = existing_paths(OTHER_LANG)

# No feeds while developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
