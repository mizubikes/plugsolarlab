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
- `categories` must be one of: `balcony-solar`, `power-stations`, `state-laws`, `reviews`, `guides`.
- Every new menu entry needs a unique `identifier` (prefixed `nav-` so it can never match a category or tag).

## Shortcodes

- `{{</* disclosure */>}}`: affiliate notice (already in the post archetype).
- `{{</* product name="..." url="..." price="$999" watts="800 W" ul3700="yes|no|pending" note="..." */>}}`: affiliate product box. Links get `rel="sponsored nofollow"`.

## Automation (GitHub Actions)

| Workflow | Schedule | What it does |
|---|---|---|
| `kit-prices.yml` | daily 13:23 UTC | `scripts/kit_prices.py` pulls kit and battery prices from brand Shopify stores into `data/kit_prices.json` / `kit_history.json` for `/prices/`. Edit the watchlist in `data/kits.yaml`. |
| `auto-draft.yml` | Sun/Mon/Wed/Fri 15:47 UTC | `scripts/auto_post.py` researches and writes a post (Claude API + web search), adds a Pixabay cover, and opens a PR. Merge to publish. Topic queue: `scripts/topics.txt`. |

Repo secrets needed: `ANTHROPIC_API_KEY`, `PIXABAY_API_KEY` (Settings → Secrets and variables → Actions).

## Netlify

- Function `netlify/functions/pvwatts.mjs` powers the calculator at `/api/pvwatts`. Set `NLR_API_KEY` in Netlify → Site configuration → Environment variables (free key from https://developer.nlr.gov/signup/). Without it the function falls back to `DEMO_KEY`, which is heavily rate-limited.

## Data pages

- `/plug-in-solar-laws-by-state/` reads `data/states.yaml`. Laws marked `enacted` show as "Legal now" or "Signed, starts soon" depending on the effective date, so a rebuild after that date flips them automatically.
- `/plug-in-solar-calculator/` uses `data/rates.yaml` (EIA state average residential rates) as the default rate.

## To do before launch

- GA4: property "plugsolarlab.com" in the MizuMakes Analytics account, ID G-7R765NBP20 (set in `hugo.toml`).
- Connect the repo in Netlify and point plugsolarlab.com DNS at it.
- Add the site to Google Search Console and submit `/sitemap.xml`.
