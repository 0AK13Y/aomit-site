# aomit.tech

Source for https://www.aomit.tech, hosted on Cloudflare Pages.

## Editing
- Articles live in `content/blogs/`, guides in `content/guides/`, other pages in `content/pages/`.
- Each file is Markdown with a short header (title, summary, section, order).
- Commit to `main` and Cloudflare Pages rebuilds and publishes the site in a minute or two.
- Push to any other branch to get a preview URL first.

## Cloudflare Pages build settings
- Build command: `pip install -r requirements.txt && python3 build-tools/build.py .`
- Build output directory: `dist`
- Environment variable: `PYTHON_VERSION` = `3.12`

## Local preview
    pip install -r requirements.txt
    python3 build-tools/build.py .
    python3 -m http.server -d dist 8000
