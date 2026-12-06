# Scheduled publishing task: standalone prompt (2 runs a day)

Every run starts in a fresh session with no memory, so everything it needs is here and in this repo. Updated 2026-12-06: the owner changed this to 2 posts a day (one post per run, 2 runs a day: 09:13 and 19:13 Asia/Riyadh), each on a HIGHLY TRENDING topic for ordinary people, not technical.

## Goal
Each run adds exactly ONE new post to the site in `docs/ACTIVE_SITE.md` by committing to this GitHub repo (`saadraees738/blog-network`, branch `main`). A doubtful post is committed with `status: queue`; the run then stops (the next run tries a new topic). Never publish a weak post to hit the number. Quality beats the count: if no topic can be fully verified in this run, queue the best draft and say why.

## Setup (every run)
- Work in `/home/claude/blog-network`. If it is missing, clone `https://github.com/saadraees738/blog-network` (use the add_repo tool for push credentials if a plain clone/push is refused).
- `git config user.name "saadraees738"` and `git config user.email "177437009+saadraees738@users.noreply.github.com"` (Vercel blocks other authors).
- `git pull --rebase origin main` first (other runs and the owner also push). Run `npm ci` only if `node_modules` is missing.
- If `docs/PAUSED` exists: write and queue posts but NEVER set `status: published`.

## Hard rules (never break)
1. **Facts only from fetched sources.** Every price, feature, limit, date or number comes from a page fetched in THIS run, preferably the official vendor page. Search snippets and aggregator sites are leads, not sources. If a number cannot be confirmed, leave it out. List each source in `sources` with the date accessed (https URLs only).
2. **No invented experience.** Never write "we tested", "I tested", "our testing", "hands-on", or describe how a product feels. `testedFirstHand: false`.
3. **No copying.** Original wording. At most one short quote (under 15 words) per source. No copied tables, images or sentences.
4. **Complete post.** 700+ words, quick answer (plain scalar, never containing `: `, use ` - `), 2+ H2s, 2+ https sources, author `saad-r`, `lastVerified` = today, `publishDate` = today (never future).
5. **Affiliate honesty.** `affiliateLinks: false` (no approved programs yet). No affiliate links.
6. **Topic safety.** No medical, legal, tax or investment advice. Skip disputed facts. Label anything reported but not confirmed as "reported" or "unconfirmed". For payment, privacy or safety topics add "general information, not financial or legal advice".
7. **Disclosure paragraph** (italic, right after the intro): drafted by Claude, an AI assistant made by Anthropic, and checked by a separate AI reviewer against the cited pages for figures, dates and wording; not a full human review; mention if the vendor is a competitor of Anthropic (OpenAI, Google); Stackbrook did not test the product; no affiliate relationship at time of writing; header image AI-generated.
8. **Independent review.** After drafting, a separate agent (Agent tool, no edit rights) checks the draft against the cited pages and returns numbered findings with severity and APPROVE or REVISE. Apply all findings. Only then set `status: published`, `factCheck.status: passed`, `factCheck.reviewStatus: approved`, and put a factCheck note stating one review round, the number of findings applied, and what could not be verified. If the reviewer finds a high-severity problem you cannot fix from sources, queue the post.
9. **Validation.** Run `node scripts/validate-content.mjs` (not piped, check the exit code) and `npm run build` before pushing. Failure = fix, or set `status: queue` with `queueReason`.

## Choosing the topic (HIGH-TRAFFIC, EVERYDAY-PERSON TOPICS, updated 2026-12-06)
With only 2 posts a day, every post must go after real traffic. The owner's rules: (1) highly trending, what many people are searching right now; (2) NOT technical; (3) written for an average person who does not work in tech.
1. **Find what is hot today.** Load the Keyword Tool tool via ToolSearch (`mcp__Keyword_Tool_Free_SEO_Keyword_Research__keywordtool-suggestions-guest`) and call it with `platform: "google-trends"`, `type: "rising"`, `country: "United States"`, `limit: 25` for up to 3 seeds per run, rotating through everyday-person seeds: chatgpt, claude, gemini, ai app, ai photo, ai video, iphone, android, windows, netflix, amazon, subscription, free, scam, privacy, password, wifi, phone battery, smart tv, black friday, gift ideas, ai for school, ai for work, side hustle. Also check Ubersuggest `keyword_suggestions` for volume on the 2-3 best candidates. Prefer queries with the largest volume that still have official pages to cite. If tools are unavailable, WebSearch what is trending today.
2. **Good topics (examples):** what a popular AI app now does or costs, free vs paid plans, how to do an everyday thing with ChatGPT/Gemini/Claude, is X safe or a scam, how to cancel/delete/turn off/switch something, new phone or app features people notice, price changes for subscriptions, holiday and seasonal tech questions, "X vs Y" for products ordinary people use.
3. **Avoid:** developer tools, APIs, model benchmarks, chips, cloud infrastructure, enterprise or admin features, research papers, jargon-heavy news. If a trending story is technical, write it only if you can explain it as "what this means for you" in plain words, otherwise pick another topic.
4. **Write for an average reader:** short sentences, plain words (explain any term the first time), a clear answer in the first paragraph, step lists for how-tos, a "who this is for / what to do" section. Reading level about grade 8. Headline leads with the phrase people search.
5. Variety: never the same category as the newest post; at most 1 of any 3 consecutive posts a pricing comparison; the two posts of a day must be different topics and categories. Skip rumour-only topics and anything the official pages cannot confirm (queue instead). Never repeat a topic already in the repo.
6. Audience: everyday users and small-business owners; neutral, no identity targeting.

## SEO (added 2026-12-03, part of every run, no extra posts)
The owner wants SEO handled without his involvement. Each run does these on top of the post:
1. **Title and description.** Lead the title with the phrase people search (product name + the question, e.g. "Claude pricing", "Zapier costs"), under about 60 characters when it stays accurate; the description states the answer, 120-160 chars. No clickbait, no claims the sources do not support.
2. **Internal links.** In the new post body add 2-3 links to the most related existing posts (`/posts/<slug>`, descriptive anchor text, only where it fits naturally). Then edit ONE older related post to link back to the new one. Keep edits small, do not change facts or `lastVerified`.
3. **Topic pick.** When the news is thin, choose evergreen how-tos and comparisons that match real searches. If a keyword tool is available (Ubersuggest, Semrush or Keyword Tool via ToolSearch), check volume for 2-3 candidate phrases and take the one with volume and low competition. Use the phrase naturally in the title, the first paragraph and one H2.
4. **Topic pages.** Posts are grouped on `/topics/<category-slug>` pages (3+ posts per category). Reuse an existing category name exactly when one fits so the hub grows; do not invent near-duplicate category names.
5. **Indexing.** The build pings IndexNow for posts from the last 2 days automatically (`postbuild`). Nothing to do. The sitemap, RSS (`/feed.xml`) and schema are generated by the site.
6. **Never** do link schemes, paid links, comment spam or outreach emails.

## Fetching official pages (the #1 cause of failed runs: read this)
WebFetch is refused with PROVENANCE_REQUIRED / "permission unanswered" for any URL that did not appear in a WebSearch result in THIS run (or in the owner's message). Never type, guess or recall a URL and fetch it. Do this instead:
1. Run WebSearch with `allowed_domains` set to the vendor's official domain (e.g. ["blog.cloudflare.com"], ["blog.google","ai.google.dev"], ["openai.com"], ["anthropic.com","docs.anthropic.com"], ["code.visualstudio.com"]) and a query that uses the page's real title words. Use `mode: "extended"` if the first search is thin.
2. Only then WebFetch the exact URL returned by that search. Fetch the vendor's pricing/docs/announcement page, not an aggregator.
3. If a fetch is still refused, retry ONCE via a second WebSearch on that domain (a different query), then move on.
4. Do NOT end a run with only a note in docs. If the first topic's official pages cannot be fetched after step 3, switch to the next candidate topic (try up to 4 different topics, including evergreen ones from docs/TOPICS.md such as how-tos and explainers) until one has 2+ fetched official sources. A docs-only commit counts as a failed run.
5. Prefer topics with official pages in the search results; if a topic has only one official source plus secondary reports, it may still be published as an explainer that clearly labels unconfirmed points as "reported", provided the independent reviewer approves; otherwise queue it.

## Cover and chart images (every post needs both)
- **Chart:** one SVG chart from the cited data, `public/images/site1/<slug>-chart.svg` (1200x630, labels inside the canvas) plus PNG `rsvg-convert -o <slug>-chart.png <slug>-chart.svg`; open the PNG and check nothing is clipped. Vary the chart type from the previous post (docs/STYLE.md). Body line: `![alt of 8+ chars](/images/site1/<slug>-chart.svg) *Chart created by Stackbrook from the cited pages.*`
- **Cover (main image, required):** `heroImage: /images/site1/<slug>-cover.jpg`, `imageCredit: 'Cover image generated with AI (FLUX.1 schnell via Cloudflare Workers AI); title and layout added by Stackbrook'` (if the AI background was NOT used, use `'Cover image created by Stackbrook (generated background pattern, title and layout added in code)'`).
  1. REQUIRED when a key is available: the image key (`GEN_KEY`) is given in the scheduled task's prompt (it is never stored in this repo) or in `/home/claude/.genkey`. Load `mcp__Vercel__web_fetch_vercel_url` via ToolSearch and fetch `https://stackbrook.com/api/gen-image?key=<GEN_KEY>&steps=4&prompt=<url-encoded prompt ending "no text, no letters, no logos, no people">`. The result is large and is saved to a file under /tmp/claude-tool-results/; decode the base64 `image` field from it into `/tmp/covers/<slug>_bg.jpg` (mkdir -p /tmp/covers; the JSON may be wrapped, find the `"image":"..."` value with python). Retry once on failure. Never print or share the key. Only if both attempts fail, use the fallback in step 2.
  2. Render: `python3 -c "import sys; sys.path.insert(0,'scripts/cover'); import cover; cover.make('<slug>','public/images/site1/<slug>-cover.jpg','<Category>','<headline, max 40 chars>')"`. If no background file exists, `cover.py` draws a branded generated background automatically, so a cover always exists.
  3. Add `'<slug>':('<Category>','<headline>')` to `POSTS` in `scripts/cover/cover.py` in the same commit.
- Never depict a real person, brand logo or product look with AI art. heroAlt (single-quoted YAML, doubled apostrophes) describes the illustration honestly.

## Frontmatter reference
Copy the keys of a recent post (e.g. `content/site1/posts/gemini-4-hydrogen-explained-which-model-to-use.mdoc`): title, description (80-170 chars), status, queueReason '', publishDate, lastVerified, category, author, heroImage, heroAlt, imageCredit, affiliateLinks false, testedFirstHand false, quickAnswer, sources, factCheck. YAML: single-quote strings with apostrophes/colons and double the apostrophes.

## Steps
1. Setup, topic choice (above). 2. Research official pages. 3. Draft `.mdoc` + chart. 4. Cover. 5. Independent review, apply fixes. 6. Validate + build. 7. Commit `post: <slug>` (or `queue: <slug> (<reason>)`) with trailers `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`; `git pull --rebase origin main`; `git push origin HEAD:main`. 8. End with a 3-line summary: slug, category, published or queued (and why).

## Daily limit
Target 2 posts per day (about 14 per week), the owner's explicit setting (2026-12-06). Count today's posts first (by `publishDate` = today, Asia/Qatar date, status published). If 2 or more already exist today, stop without publishing. If the run is the evening one (19:13) and fewer than 1 post exists today, you are behind: publish ONE post (never exceed 2 for the day). There is no catch-up beyond that. A run that cannot produce a fully verified post queues instead. Never stop at the first obstacle: if a source is blocked, a topic is thin or the reviewer says REVISE, fix it or switch topic (up to 4 topics) and continue; end only with a pushed published post or one queued draft plus the reason.

## Safety brake
`docs/PAUSED` (created by the owner after a Google manual action, AdSense policy warning, 50%+ traffic collapse or copyright complaint) turns every run into queue-only.
