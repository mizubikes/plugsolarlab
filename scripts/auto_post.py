"""
PlugSolarLab auto-draft generator (ported from the MizuMakes drafter).

Runs in GitHub Actions. Picks a topic, researches it with Claude + web search,
writes a Hugo post in the PlugSolarLab voice, pulls a Pixabay cover image, converts
it to WebP under 150KB, and writes everything into the repo. The workflow then
opens a PR so Jared can review the Netlify deploy preview and merge to publish.
"""

import datetime as dt
import base64
import io
import json
import os
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import anthropic
import requests
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "content" / "posts"
IMAGES_DIR = ROOT / "static" / "images"
TOPICS_FILE = ROOT / "scripts" / "topics.txt"
# Pixabay photo IDs already used as covers, so a photo never repeats across posts
USED_COVERS_FILE = ROOT / "scripts" / "used_covers.txt"
# Outside the repo so it doesn't get committed with the post
PR_BODY_FILE = Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "pr_body.md"

MODEL = "claude-sonnet-5-5"
# Swap in a PlugSolarLab-specific tracking ID if you create one in Amazon Associates
AMAZON_TAG = "mizubikes-web-20"
CATEGORIES = ["balcony-solar", "power-stations", "state-laws", "guides", "reviews"]
COVER_MAX_BYTES = 150 * 1024
PACIFIC = ZoneInfo("America/Los_Angeles")
VISION_MODEL = "claude-haiku-5-5"
MAX_VISION_CHECKS = 15
# Used when no stock photo passes the visual check; the PR flags it for a swap
FALLBACK_COVER = "/images/plugsolarlab-default-cover.webp"

# Reject stock results that show people, renders, or anything off-topic
BANNED_TAGS = {
    "woman", "women", "man", "men", "girl", "boy", "person", "people", "lady",
    "model", "fashion", "beauty", "portrait", "face", "female", "male", "child",
    "fantasy", "character", "render", "rendering", "3d render", "cgi", "daz",
    "costume", "dress", "sexy", "cosplay", "doll", "avatar", "animation",
    "illustration", "vector", "cartoon", "clipart", "icon", "logo", "drawing",
    # "solar" also matches space, the sun, planets and sunsets
    "space", "planet", "galaxy", "universe", "astronomy", "eclipse", "sunset",
    "sunrise", "moon", "star", "stars", "solar system", "flare",
    # utility-scale farms are the wrong picture for plug-in solar
    "solar farm", "solar park", "power plant", "wind turbine", "wind farm",
    "calculator", "watch", "toy",
}
# A cover must be tagged as solar hardware specifically.
REQUIRED_TAGS = {
    "solar panel", "solar panels", "solar", "photovoltaic", "photovoltaics",
    "solar energy", "solar power", "solar module", "pv", "balcony",
}
FALLBACK_QUERIES = ["solar panel balcony", "solar panel house", "solar panels", "photovoltaic panel"]


def today_pacific() -> dt.date:
    return dt.datetime.now(PACIFIC).date()


def set_output(name: str, value: str) -> None:
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")
    print(f"{name}={value}")


def existing_posts() -> list[dict]:
    posts = []
    # Flat posts (name.md) and page bundles (name/index.md)
    files = list(POSTS_DIR.glob("*.md")) + list(POSTS_DIR.glob("*/index.md"))
    for p in sorted(files):
        text = p.read_text(encoding="utf-8", errors="ignore")
        stem = p.parent.name if p.name == "index.md" else p.stem
        title = re.search(r'^title:\s*"?(.+?)"?\s*$', text, re.M)
        slug = re.search(r"^slug:\s*\"?(.+?)\"?\s*$", text, re.M)
        posts.append({
            "title": title.group(1) if title else stem,
            "url": f"/posts/{slug.group(1) if slug else stem}/",
        })
    return posts


def next_seed_topic() -> str | None:
    if not TOPICS_FILE.exists():
        return None
    lines = [l.strip() for l in TOPICS_FILE.read_text(encoding="utf-8").splitlines()]
    topics = [l for l in lines if l and not l.startswith("#")]
    if not topics:
        return None
    first = topics[0]
    remaining = [l for l in lines if l.strip() != first]
    TOPICS_FILE.write_text("\n".join(remaining).strip() + "\n", encoding="utf-8")
    return first


SYSTEM_PROMPT = f"""You write for plugsolarlab.com, a plug-in (balcony) solar site run by Jared, an engineer in Southern California with a background in embedded systems, motion control, and medical device process development. Readers are US renters and homeowners deciding whether a plug-in solar kit or a battery is worth buying, whether it's legal where they live, and which one to get.

Angle: data first. PlugSolarLab does not test kits hands-on; it models and compares them. Ground every post in numbers and rules:
- Production: annual kWh for a given panel size, tilt and orientation, citing NLR (formerly NREL) PVWatts or other published modeling. Explain why vertical balcony mounting, shading and orientation cut output.
- Money: savings = kWh you actually use x your electric rate. Cite EIA state average residential rates. Explain that most plug-in laws don't pay for power exported to the grid, so self-consumption matters. Show payback math with the inputs visible.
- Rules: state law status, wattage caps (usually 1,200 W AC, 1,920 W in Colorado), UL 3700 certification, utility registration forms, renter and HOA protections. Cite the bill number and the state legislature or governor's office where possible.
- Hardware: microinverter output limits, GFCI and circuit loading, panel wattage and efficiency, battery capacity in kWh and $/kWh, round-trip efficiency, warranty years. Compare products on published specs and price, never on marketing claims.
- Say plainly when something isn't worth it (low electric rates, heavy shade, north-facing balconies, states without a law).

Voice: conversational, technically grounded, honest about real-world tradeoffs, practical decision-making over hype. Write in prose with short paragraphs and ## subheadings. A compact Markdown table is welcome when comparing products, states or numbers; otherwise avoid bullet-heavy articles and listicle filler. No generic AI phrasing ("In today's fast-paced world", "game-changer", "dive in", "harness the power of the sun", "whether you're a renter or a homeowner"). Never claim Jared installed, tested or measured anything; frame hands-on claims as what the specs, models and reporting show. Write in second and third person only: never use first person ("I", "my", "me", "we", "our", "us"), including for assumptions or arithmetic. Say "this estimate assumes..." or "the math shows...", and refer to site tools as "the payback calculator" or "the state law tracker", not "our".

Originality: facts from sources are fine, wording must be entirely your own. Never copy or closely mirror sentences from any article or press release. No quotes longer than a few words.

Accuracy: every spec, price, law, effective date and number must come from your web searches. Laws change fast in this category, so prefer sources from the last few months and say "as of" with the month. If you can't verify something, leave it out. End the body with a short "Sources" section listing only the 4-7 most important sources (bill pages, official product pages, EIA/NLR data and the main reporting), each as a Markdown link with a short descriptive name. Do not list every page you searched.

Prices: US dollars only, from US retailers or US list prices. Never use other currencies or convert from them. If you can only find a non-USD price, omit the price. Many European balcony solar products are not sold in the US; don't recommend them to US readers.

Affiliate links: when you mention a specific product someone might buy, link it with an Amazon search URL in this exact form: https://www.amazon.com/s?k=URL+ENCODED+PRODUCT+NAME&tag={AMAZON_TAG}
Never invent Amazon product IDs. Add one line near the top of the body: "*PlugSolarLab may earn a commission from links in this post.*"

Internal links: link to 2-4 related existing PlugSolarLab pages where they genuinely fit, using the relative URLs provided, with descriptive anchor text (never "click here"). The state law tracker (/plug-in-solar-laws-by-state/), payback calculator (/plug-in-solar-calculator/) and price tracker (/prices/) almost always fit.

Search: pick the one phrase a person would type into Google for this topic (the primary keyword, e.g. "is balcony solar legal in california"). Use it naturally in the title, in the first two sentences of the body, and in at least one ## subheading. Write ## subheadings as the questions people search for. Open with a direct answer to the search question in the first paragraph, then go deeper. Never stuff keywords.

Length: 1000-1600 words.
"""


def build_user_prompt(seed: str | None, posts: list[dict]) -> str:
    today = today_pacific().isoformat()
    existing = "\n".join(f"- {p['title']} ({p['url']})" for p in posts) or "(none)"
    if seed:
        topic_line = f"Write about this topic: {seed}"
    else:
        topic_line = (
            "Pick ONE topic yourself: a plug-in solar question with clear search demand, such as whether balcony solar is "
            "legal in a specific state, a state law that changed in roughly the last two weeks, a kit or battery comparison on "
            "published specs and price, or a payback question for a specific state or living situation. "
            "It must NOT already be covered by an existing post below."
        )
    return f"""Today is {today}.

{topic_line}

Existing PlugSolarLab posts (avoid duplicates, use for internal links):
- Plug-in solar laws by state tracker (/plug-in-solar-laws-by-state/)
- Plug-in solar payback calculator (/plug-in-solar-calculator/)
- Plug-in solar kit and battery prices (/prices/)
{existing}

Research with web search first, then respond with ONLY a JSON object (no code fence, no other text) with these keys:
"title": post title, 40-60 characters, primary keyword near the front, no clickbait, no prices (they go stale)
"slug": lowercase-hyphenated slug
"description": meta description, 120-155 characters, includes the primary keyword and says what the reader will learn
"category": exactly one of {CATEGORIES} (balcony-solar = plug-in kits, how they work, installation, output; power-stations = batteries and power stations that pair with plug-in solar; state-laws = legality, bills, caps and utility rules in a specific state; guides = payback, savings, buying advice and explainers; reviews = single-product or head-to-head product comparisons)
"tags": 2-5 short tags; never use a category name as a tag
"image_query": 2-4 word stock-photo search naming a physical object, e.g. "solar panel balcony", "solar panels house", "portable power station", "solar panel wall". It must contain "solar" or "power station". No brand names, no people, no abstract words, never "sun" or "solar energy" alone.
"image_alt": descriptive alt text for a generic photo of that object
"body": the full article body in Markdown, without front matter or an H1
"""


def generate_post(seed: str | None, posts: list[dict]) -> dict:
    client = anthropic.Anthropic()
    messages = [{"role": "user", "content": build_user_prompt(seed, posts)}]
    tools = [{
        "type": "web_search_20250305",
        "name": "web_search",
        "max_uses": 10,
        "allowed_callers": ["direct"],
    }]

    for _ in range(6):
        resp = client.messages.create(
            model=MODEL,
            max_tokens=16000,
            system=SYSTEM_PROMPT,
            tools=tools,
            messages=messages,
        )
        if resp.stop_reason == "pause_turn":
            messages.append({"role": "assistant", "content": resp.content})
            continue
        break

    text = "".join(b.text for b in resp.content if b.type == "text").strip()
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        sys.exit(f"Model did not return JSON:\n{text[:2000]}")
    data = json.loads(match.group(0))

    # Web search citations sometimes leak into the JSON body as raw markup:
    # (cite index="20-6">54 °C</cite> or <cite index="...">...</cite>
    for key in ("body", "description", "title"):
        data[key] = re.sub(r'[(<]cite index="[^"]*">(.*?)</cite>', r"\1", data[key], flags=re.S)
        data[key] = re.sub(r"</?cite[^>]*>", "", data[key])
    # Sometimes the model double-escapes newlines, leaving literal "\\n" in the body
    if data["body"].count("\\n") > data["body"].count("\n"):
        data["body"] = data["body"].replace("\\n", "\n")
    if "cite index=" in data["body"]:
        sys.exit("Citation markup still present in body; refusing to write the post")

    if len(data["description"]) > 160:
        cut = data["description"][:157].rsplit(" ", 1)[0].rstrip(",;:")
        data["description"] = cut + "..."
    if data["category"] not in CATEGORIES:
        data["category"] = "guides"
    # A term used as both a category and a tag breaks the PaperMod nav build
    cats_lower = {c.lower() for c in CATEGORIES}
    data["tags"] = [t for t in data["tags"] if t.lower() not in cats_lower]
    data["slug"] = re.sub(r"[^a-z0-9-]+", "-", data["slug"].lower()).strip("-")
    return data


def fetch_cover(query: str, slug: str) -> tuple[str, str, str]:
    """Returns (image path for front matter, caption, Pixabay page URL)."""
    key = os.environ["PIXABAY_API_KEY"]

    def search(q: str, category: str | None = None) -> list[dict]:
        params = {
            "key": key,
            "q": q[:100],
            "image_type": "photo",
            "orientation": "all",
            "safesearch": "true",
            "per_page": 30,
        }
        if category:
            params["category"] = category
        r = requests.get("https://pixabay.com/api/", params=params, timeout=30)
        r.raise_for_status()
        return r.json().get("hits", [])

    def tag_sets(hit: dict) -> tuple[set, set]:
        tags = {t.strip().lower() for t in hit.get("tags", "").split(",")}
        return tags, {w for t in tags for w in t.split()}

    def not_banned(hit: dict) -> bool:
        tags, words = tag_sets(hit)
        return not (tags & BANNED_TAGS or words & BANNED_TAGS)

    def has_print_tag(hit: dict) -> bool:
        tags, _ = tag_sets(hit)
        return bool(tags & REQUIRED_TAGS)

    def looks_right(hit: dict) -> bool:
        """Ask Claude to look at the photo. Pixabay tags are keyword-stuffed and can't be trusted."""
        try:
            img_bytes = requests.get(hit["webformatURL"], timeout=30).content
            resp = anthropic.Anthropic().messages.create(
                model=VISION_MODEL,
                # The model may reason before answering; a tiny budget returns empty text
                max_tokens=1024,
                messages=[{"role": "user", "content": [
                    {"type": "image", "source": {
                        "type": "base64", "media_type": "image/jpeg",
                        "data": base64.b64encode(img_bytes).decode()}},
                    {"type": "text", "text": (
                        "Is this a real photograph whose main subject is clearly solar panels on a home, "
                        "balcony, wall, yard or roof, or a portable power station or home battery? Not a "
                        "large solar farm, not space or the sun, not a person as the main subject, not an "
                        "illustration or CGI render. Answer only YES or NO.")},
                ]}],
            )
            answer = "".join(b.text for b in resp.content if b.type == "text").strip().upper()
            print(f"  vision answer: {answer!r} (stop={resp.stop_reason})")
            return "YES" in answer and "NO" not in answer.replace("YES", "")
        except Exception as e:
            print(f"Vision check failed for {hit.get('pageURL')}: {e}")
            return False

    used: set[int] = set()
    if USED_COVERS_FILE.exists():
        used = {int(x) for x in USED_COVERS_FILE.read_text().split() if x.strip().isdigit()}

    photo = None
    seen: set[int] = set(used)
    checks = 0
    attempts = [(query, None), (query, "industry"), (query, "science")]
    attempts += [(q, None) for q in FALLBACK_QUERIES]
    for q, cat in attempts:
        hits = [h for h in search(q, cat) if h["id"] not in seen and not_banned(h)]
        # Photos tagged as solar hardware first, then the rest
        hits.sort(key=lambda h: not has_print_tag(h))
        for h in hits:
            seen.add(h["id"])
            if checks >= MAX_VISION_CHECKS:
                break
            checks += 1
            ok = looks_right(h)
            print(f"Cover check {checks}: {'PASS' if ok else 'reject'} {h['pageURL']} tags={h.get('tags')!r}")
            if ok:
                photo = h
                break
        if photo or checks >= MAX_VISION_CHECKS:
            break
    if not photo:
        print("No stock photo passed the visual check; using fallback cover")
        return FALLBACK_COVER, "", "NONE (fallback cover used, swap in a real one before merging)"

    with USED_COVERS_FILE.open("a", encoding="utf-8") as f:
        f.write(f"{photo['id']}\n")

    raw = requests.get(photo["largeImageURL"], timeout=60).content
    img = Image.open(io.BytesIO(raw)).convert("RGB")
    img.thumbnail((1200, 1600))

    quality = 75
    while True:
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=quality, method=6)
        if buf.tell() <= COVER_MAX_BYTES or quality <= 40:
            break
        quality -= 5
        if quality <= 55:
            img.thumbnail((int(img.width * 0.85), int(img.height * 0.85)))

    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"{slug}-cover.webp"
    (IMAGES_DIR / filename).write_bytes(buf.getvalue())
    caption = f"Photo: {photo['user']} / Pixabay"
    return f"/images/{filename}", caption, photo["pageURL"]


def yaml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main() -> None:
    posts = existing_posts()
    seed = next_seed_topic()
    data = generate_post(seed, posts)

    image_path, caption, pixabay_url = fetch_cover(data["image_query"], data["slug"])

    tags = ", ".join(yaml_str(t) for t in data["tags"])
    front = f"""---
title: {yaml_str(data["title"])}
date: {today_pacific().isoformat()}
description: {yaml_str(data["description"])}
slug: {data["slug"]}
categories: [{yaml_str(data["category"])}]
tags: [{tags}]
cover:
  image: "{image_path}"
  alt: {yaml_str(data["image_alt"])}
  caption: {yaml_str(caption)}
  relative: false
draft: false
---

"""
    post_file = POSTS_DIR / f"{data['slug']}.md"
    post_file.write_text(front + data["body"].strip() + "\n", encoding="utf-8")

    PR_BODY_FILE.write_text(
        f"""**{data["title"]}**

{data["description"]}

- Category: {data["category"]}
- Topic source: {"seed list: " + seed if seed else "picked by Claude from recent news"}
- Cover photo: {pixabay_url}

Check the Netlify deploy preview below. Merge to publish, close to skip.
Spot-check specs and prices against the Sources section before merging.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01DcwSkuFJbYbT5J77W6A2FH
""",
        encoding="utf-8",
    )

    set_output("slug", data["slug"])
    set_output("title", data["title"].replace("\n", " "))
    set_output("pr_body", str(PR_BODY_FILE))


if __name__ == "__main__":
    main()
