# aomit.tech

Source for https://www.aomit.tech, hosted on Cloudflare Workers static assets.

## Editing
- Articles live in `content/blogs/`, guides in `content/guides/`, other pages in `content/pages/`.
- Each file is Markdown with a short header (title, summary, section, order).
- Commit to `main` and Cloudflare rebuilds and publishes the site in a minute or two.
- Push to any other branch to get a preview URL first.

## Cloudflare build settings (Workers Builds)
- Build command: `pip install -r requirements.txt && python3 build-tools/build.py .`
- Deploy command: `npx wrangler deploy` (reads `wrangler.jsonc`, which serves `dist/` as static assets)
- The `name` in `wrangler.jsonc` must match the Worker's name in the dashboard.

## Local preview
    pip install -r requirements.txt
    python3 build-tools/build.py .
    python3 -m http.server -d dist 8000
