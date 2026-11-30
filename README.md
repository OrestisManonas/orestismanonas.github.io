# orestismanonas.github.io

My personal website: projects, blog and about me. Built with [Pelican](https://getpelican.com)
(a Python static site generator) and deployed to GitHub Pages.

Live at **https://orestismanonas.github.io**

## Structure
```
content/posts/     Blog posts (Markdown)
content/pages/     About and Projects pages
content/images/    Images
content/files/     Downloads, e.g. your CV
theme/             Custom HTML templates and CSS
pelicanconf.py     Settings + the list of projects (PROJECTS)
publishconf.py     Settings for the live site
.github/workflows/ Automatic deploy on every push to main
```

## Run locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pelican -lr          # serves at http://localhost:8000 and rebuilds on changes
```

## Add a blog post
Create `content/posts/my-post.md`:
```markdown
Title: My post
Date: 2026-12-01
Summary: One-line description.

Post text in Markdown...
```

## Add a project
Add an entry to `PROJECTS` in `pelicanconf.py` (name, description, tech, repo, demo).

## Add your CV
Put the PDF in `content/files/` (e.g. `cv.pdf`) and set `CV_FILE = "cv.pdf"` in `pelicanconf.py`.

## Deploy
Every push to `main` builds and publishes the site through GitHub Actions.
