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
image: /assets/images/slug.svg
image_alt: "Short description of the visual."
---

Article body in Markdown.
```

3. Generate a code-native SVG visual at `assets/images/slug.svg` (see below).
4. Commit and push to `main`.

The site automatically puts the newest article in the lead spot, lists older essays chronologically below, computes reading time, and updates search (`search.json`), RSS (`feed.xml`), and `sitemap.xml`.

## Visuals rule: code-native only

- **No raster images (PNG, JPG, WebP, GIF).** Every visual must be AI-generated as native code on the machine—lightweight standalone SVG in `assets/images/` (or minimal inline vector/canvas code) so the site stays tiny, instant, crisp at every DPI, and free of image-hosting or caching bloat.
- **Standard frame:** `640×400` (`16:10`, `viewBox="0 0 640 400"`), styled as **ink-on-paper diagrams** (`#f4f2ec` subtle vellum ground, `#1a1a18` ink, `#e3e0d6` faint grid, `#274736` forest green and `#9a5b25` amber accents) so every essay's graphic integrates natively with the paper page at both hero and thumbnail sizes.
- `image` is optional—text-only essays still render cleanly without broken frames.

> This repository is **public**. Keep unpublished drafts local until ready to publish.

## Structure

- `_posts/` — published essays (`YYYY-MM-DD-slug.md`)
- `_layouts/` — page shell and essay template
- `assets/images/` — code-native SVG visuals (`640×400`)
- `assets/style.css` — 4px-grid stylesheet
- `assets/app.js` — lightweight modal search
- `templates/article.md` — minimal article starter
- `_config.yml` — site settings and defaults
