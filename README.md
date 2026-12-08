# plugsolarlab.com

Plug-in (balcony) solar, home battery and power station testing site.

**Stack:** Hugo 0.159.1 (extended) · PaperMod (git submodule) · Netlify (config in `netlify.toml`) · GitHub `mizubikes/plugsolarlab`

## Local dev (PowerShell)

```powershell
cd C:\Users\jshim\Documents\Sites\plugsolarlab
git submodule update --init --recursive
hugo server
```

## New post

```powershell
cd C:\Users\jshim\Documents\Sites\plugsolarlab
hugo new posts/my-post-slug.md
```

- Flat `.md` files in `content/posts/`, images in `static/images/` with absolute paths (`/images/name.webp`, `relative: false`).
- Posts go live with `draft: false`.
- `categories` must be one of: `balcony-solar`, `power-stations`, `state-laws`, `reviews`, `guides`. When a category gets its first post, uncomment its tab in `hugo.toml`.
- Every new menu entry needs an `identifier`.

## Shortcodes

- `{{</* disclosure */>}}`: affiliate notice (already in the post archetype).
- `{{</* product name="..." url="..." price="$999" watts="800 W" ul3700="yes|no|pending" note="..." */>}}`: affiliate product box. Links get `rel="sponsored nofollow"`.

## To do before launch

- Set the GA4 ID in `hugo.toml` (`services.googleAnalytics.id`).
- Connect the repo in Netlify and point plugsolarlab.com DNS at it.
- Add the site to Google Search Console and submit `/sitemap.xml`.
