# Blog

My personal website and blog, built with [Pelican](https://getpelican.com) (a Python static site generator) and deployed to GitHub Pages.

## Structure
```
content/posts/     Blog posts (Markdown)
content/pages/     Standalone pages like About
content/images/    Images
theme/             Custom HTML templates and CSS
pelicanconf.py     Settings for local development
publishconf.py     Settings for the live site
.github/workflows/ Automatic deploy on every push to main
```

## Run locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pelican -lr          # build, serve at http://localhost:8000 and rebuild on changes
```

## Write a post
Create `content/posts/my-post.md`:
```markdown
Title: My post
Date: 2026-12-01
Summary: One-line description.

Post text in Markdown...
```

## Deploy
Every push to `main` builds and publishes the site through GitHub Actions.
In the repo: Settings → Pages → Source: **GitHub Actions**.
