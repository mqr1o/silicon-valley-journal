# Silicon Valley Journal

An independent journal founded by **Aansh Bali** (`@mqr1o`) and **Jack Ten Bosch** (`@gojack10`).

Live site: **https://mqr1o.github.io/silicon-valley-journal/**

## Publish an article

GitHub Pages builds this Jekyll site directly from `main`.

1. Add a Markdown file in `_posts/` named `YYYY-MM-DD-slug.md` (future-dated files do not publish).
2. Add minimal front matter (`author` is optional; omit it to display only the publication date):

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

The site automatically puts the newest article in the lead spot, lists older essays chronologically below, and updates search (`search.json`), RSS (`feed.xml`), and `sitemap.xml`.

## Visuals rule: code-native only

- **No raster images (PNG, JPG, WebP, GIF).** Every visual must be AI-generated as native code on the machine: lightweight standalone SVG in `assets/images/` (`<= 8 KB` raw) so the site stays tiny, instant, crisp at every DPI, and free of image-hosting or caching bloat.
- **Standard frame:** `640×400` (`16:10`, `viewBox="0 0 640 400"`), styled as ink-on-paper diagrams (transparent background on `#f4f2ec` vellum frame, charcoal `#1a1a18` ink, `#274736` forest green and `#9a5b25` amber accents, Times New Roman labels).
- `image` is optional. Text-only essays render cleanly without broken frames.

## Invariant floor (git hook + CI)

Enable the local `pre-push` hook once after cloning:

```sh
git config core.hooksPath .githooks
```

`scripts/check-invariants.py` runs before every push and on GitHub Actions to enforce:

1. Single layout shell (`default`) with inlined CSS/JS, zero external origins, and zero inline `style=` attributes.
2. Pure native Times New Roman on six fixed sizes (`14, 18, 20, 24, 36px`, plus `56px` for the nameplate only), with monospace only for code.
3. Strict 4px spacing scale and `content-visibility: auto` on archive rows.
4. Code-native SVG visuals only (zero raster files, valid XML, `640×400`, `<= 8 KB`, no embedded `<image>`).
5. Minimal `_posts/YYYY-MM-DD-slug.md` contract (required `title`, no legacy bloat keys).
6. Zero em dashes, middle-dot separators, or `min read` filler.
7. Hard byte budgets (`_includes/style.css <= 6 KB`, `_includes/search.js <= 2.5 KB`, shell + CSS + JS `<= 4 KB` gzipped so every page fits inside a single 14 KB TCP round-trip).

> This repository is **public**. Keep unpublished drafts local until ready to publish.

## Structure

- `_posts/`: published essays (`YYYY-MM-DD-slug.md`)
- `_layouts/`: page shell and essay template
- `_includes/`: inlined `style.css` and `search.js`
- `assets/images/`: code-native SVG visuals (`640×400`)
- `scripts/check-invariants.py`: structural invariant checker
- `.githooks/pre-push`: local push gate
- `templates/article.md`: minimal article starter
- `_config.yml`: site settings and defaults
