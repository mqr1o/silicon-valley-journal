# Silicon Valley Journal

An independent journal founded by **Aansh Bali and Jack Ten Bosch**, co-founders and writers.

**[Read the founding draft](https://mqr1o.github.io/silicon-valley-journal/)** · **[Writers’ desk](https://mqr1o.github.io/silicon-valley-journal/writers/)**

A responsive newspaper design with article pages, article search, device-local saving, sharing, print styles, RSS, and a source-linked Riemann hypothesis launch collection. The visual direction uses classic newspaper conventions and original typography/layout; it does not reproduce WSJ branding.

## Publishing

GitHub Pages builds this Jekyll site directly from the root of `main`. No custom Actions workflow or paid service is required. Add a Markdown file to `_posts` to publish; the homepage, search index, feed, and sitemap update together.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [templates/article.md](templates/article.md).

## Access

Owner: `mqr1o` (Aansh). Only additional invited writer: `gojack10` (Jack). He must accept GitHub’s invitation before his write access is active. Write access covers the full repository. CODEOWNERS is for review routing, not authentication. No browser-side password or shared token is used. Public visitors can fork or propose changes, but cannot publish to this repository without write permission.

## Editorial status

The initial three articles are **AI-assisted drafts pending founder review**. They are not attributed to either founder as authored or approved pieces. Riemann’s hypothesis is presented as open, not solved. Source documents are linked to their institutional hosts, not copied into this repository. The working publication name has not received legal or domain clearance.

## Local preview

With a supported Ruby and Bundler installed:

```sh
bundle install
bundle exec jekyll serve --baseurl /silicon-valley-journal
```

Open `http://localhost:4000/silicon-valley-journal/`.

## Files

- `_posts/`: articles as Markdown plus metadata
- `_layouts/`: page and article templates
- `assets/`: original illustration, styles, and small vanilla JavaScript enhancement
- `_config.yml`: title, URLs, and publishing settings
- `research/SOURCES.md`: provenance of launch research

External Google Fonts are optional enhancements; local serif and sans-serif fallbacks keep the site usable if they are blocked. Search and reading controls use JavaScript; all articles and navigation render without it. No analytics, newsletter signup, paywall, or fake market data is included.

No license for republication of editorial content is granted. Source articles and brand belong to their respective authors/owners. Any external documents retain their original terms.
