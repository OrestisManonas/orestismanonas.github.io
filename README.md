# orestismanonas.github.io

My personal website in English and Greek: projects, blog and about me. Built with [Pelican](https://getpelican.com)
(a Python static site generator) and deployed to GitHub Pages.

Live at **https://orestismanonas.github.io**

## Languages
English is the main site (`/`), Greek lives at `/el/`. The **ΕΛ / EN** button in the
header switches to the same page in the other language, or to that language's home page
if the page hasn't been translated.

## Structure
```
content/en/posts/   English blog posts (Markdown)
content/en/pages/   English About and Projects pages
content/el/posts/   Greek blog posts
content/el/pages/   Greek About and Projects pages
content/images/     Images (shared)
content/files/      Downloads, e.g. your CV (shared)
theme/              Custom HTML templates and CSS
pelicanconf.py      English settings, menu text (T) and the list of projects (PROJECTS)
pelicanconf_el.py   Greek settings: only what differs from English
publishconf*.py     Settings for the live site
Makefile            Shortcuts: make dev, make build
.github/workflows/  Automatic deploy on every push to main
```

## Run locally
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
make dev             # serves both languages at http://localhost:8000, rebuilds on save
```

## Add a blog post
Create `content/en/posts/my-post.md`:
```markdown
Title: My post
Date: 2026-12-01
Summary: One-line description.

Post text in Markdown...
```
To translate it, create `content/el/posts/my-post.md` with **the same file name**.
The file name becomes the URL, and that's how the two versions are linked.

## Add a project
Add an entry to `PROJECTS` in `pelicanconf.py`. Name and description have an `en` and an `el` version.

## Update the CV
The PDFs in `content/files/` are exported from the **public copies** of the CV in Google Drive
("Orestis Manonas - CV" and "Ορέστης Μανώνας - Βιογραφικό"), which have no phone number.
After changing a CV: update its public copy, export it as PDF (File → Download → PDF), and
replace `orestis-manonas-cv-en.pdf` or `orestis-manonas-cv-el.pdf`. Each language links to its own
CV (`CV_FILE` in `pelicanconf.py` and `pelicanconf_el.py`).

## Deploy
Every push to `main` builds and publishes the site through GitHub Actions.

## License

The site's code and theme are released under the [MIT License](LICENSE).
The blog posts, project write-ups and images are © Orestis Manonas.
