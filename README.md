# Silicon Valley Journal

An independent journal founded by **Aansh Bali** (`@mqr1o`) and **Jack Ten Bosch** (`@gojack10`).

Live site: **https://mqr1o.github.io/silicon-valley-journal/**

## Publish an article

GitHub Pages builds this Jekyll site directly from `main`. No Actions workflow or build step is needed.

1. Add a Markdown file in `_posts/` named `YYYY-MM-DD-slug.md` (future-dated files do not publish).
2. Add minimal front matter:

```markdown
---
title: "Your headline"
author: Jack Ten Bosch
summary: "Optional one-line summary."
---

Article body in Markdown.
```

3. Commit and push to `main`.

The site automatically lists articles newest-first, computes reading time, and updates search (`search.json`), RSS (`feed.xml`), and `sitemap.xml`.

Optional front-matter fields for articles with a figure: `image`, `image_alt`, `image_caption`.

> This repository is **public**. Keep unpublished drafts local until ready to publish.

## Structure

- `_posts/` — published articles (`YYYY-MM-DD-slug.md`)
- `_layouts/` — page shell and article template
- `assets/` — stylesheet (`style.css`), search script (`app.js`), images
- `templates/article.md` — minimal article starter
- `_config.yml` — site settings and defaults
