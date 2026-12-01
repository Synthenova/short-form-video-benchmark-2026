# Short-Form Video Engagement Benchmark 2026 (`n = 1,500`) & Research Tool Directory

An open, reproducible dataset of **1,500 deduplicated public short-form videos** — **500 TikToks, 500 Instagram Reels, and 500 YouTube Shorts** — evenly balanced across five commercial niches (`n = 100` per platform per niche), paired with Python/SQL outlier-detection starters and a structured comparison of short-form video research tools.

- **Full written report:** [Short-Form Video Engagement Benchmark 2026 (ContHunt)](https://conthunt.app/blog/short-form-video-engagement-benchmark-2026)
- **Raw CSV (1,500 rows, 384 KB):** [`observations.csv`](https://conthunt.app/public/research/short-form-video-engagement-benchmark-2026/observations.csv)
- **Summary stats, regexes & read-only SQL (30 KB):** [`summary.json`](https://conthunt.app/public/research/short-form-video-engagement-benchmark-2026/summary.json)
- **Free browser calculators (no login):** [Viral Outlier Score Calculator](https://conthunt.app/tools/viral-outlier-score-calculator) · [YouTube Shorts Outlier Finder](https://conthunt.app/tools/youtube-shorts-outlier-finder) · [All Free Tools](https://conthunt.app/tools)

> **Disclosure:** This repository is maintained by [ContHunt](https://conthunt.app). All statistics below are computed directly from the attached public CSV (`SHA-256: 7ffe747545cbd45fe3912d0a30a96472348b705a74ce4ac3829a6a0ef42ce675`). Competitor capabilities and pricing are documented transparently with verification dates and caveats.

---

## Suggested Repository Structure

```text
short-form-video-benchmark-2026/
├── README.md                          # Overview, verified tables, tool matrix, MCP setup
├── LICENSE-DATA.md                    # CC BY 4.0 attribution terms for dataset & summaries
├── data/
│   ├── observations.csv               # 1,500-row public metadata CSV (20 columns)
│   └── summary.json                   # Precomputed percentiles, QA funnel, SQL, regexes
├── scripts/
│   ├── analyze_benchmark.py           # Reproduces platform, niche, duration & hashtag tables
│   └── outlier_detector.py            # Computes log-scale & p90 outlier flags from CSV
└── sql/
    └── outlier_queries.sql            # DuckDB / Postgres starter queries for outlier mining
```

---

## 1. Cross-Platform Benchmark Summary (`n = 1,500`)

Extracted **23 November 2026 at 08:53 UTC** covering posts published between **1 January 2026 and 16 November 2026** (every post at least 7 days old at extraction), filtered from 80,808 initial 2026 candidates to remove non-English captions, disclosed ads/paid partnerships, and incomplete rows.

Because short-form reach is severely right-skewed (on TikTok, the sample **mean of 331,397 views is 117.6× the median of 2,818**), every benchmark below reports **medians (p50), interquartile ranges (p25–p75), and breakout thresholds (p90)**.

| Platform | Sample (`n`) | Median Views (p50) | Views IQR (p25–p75) | Breakout Views (p90) | p90 / Median Skew | Median Like-to-View | Like-to-View IQR | Median Comment-to-View | Median Share-to-View | Median Duration |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **TikTok** | 500 | 2,818 | 475–38,921 | 202,504 | **71.9×** | 4.85% | 2.57%–7.92% | 0.09% | 0.19% | 51.7s (`n=430`) |
| **Instagram Reels** | 500 | 3,068 | 670–15,621 | 78,858 | **25.7×** | **5.20%** | 2.66%–8.44% | **0.22%** | n/a* | 39.0s (`n=500`) |
| **YouTube Shorts** | 500 | 998 | 233–3,130 | 29,277 | **29.3×** | 1.77% | 0.98%–3.12% | 0.10% | n/a* | 37.0s (`n=500`) |

*\*Only TikTok consistently exposes public share counts (`n = 500`). Public saves were populated on 2 TikTok rows and 0 Reels/Shorts rows, so saves are omitted. Duration was present on 430 of 500 TikTok rows and all 500 Reels and Shorts rows.*

### Key Empirical Findings
1. **3× Like-Rate Gap:** Instagram Reels (5.20%) and TikTok (4.85%) earn roughly triple the median like-to-view ratio of YouTube Shorts (1.77%). A 3.5% like rate is top-quartile on Shorts (`p75 = 3.12%`) but below median on Reels and TikTok.
2. **TikTok Upside vs. Reels Floor:** Reels has a slightly higher median (3,068 vs. 2,818) and p25 floor (670 vs. 475), while TikTok's top decile reaches 202,504 views — **2.6× Reels** and **6.9× Shorts**.
3. **Longer Clips Correlate with Higher Like-to-View on Every Platform:** Within each platform separately (`n = 1,430` clips with duration), moving from `<15s` to `60s+` lifts median like-to-view from **3.71% → 5.94%** on TikTok, **2.55% → 5.92%** on Instagram Reels, and **0.92% → 2.76%** on YouTube Shorts. *(Observational correlation, not causation.)*
4. **No Lift from 8+ Hashtags:** All three platforms shared a median of 5 hashtags. Clips with 8+ hashtags recorded lower median views on TikTok (`686`, `n=19` vs. `3,070` for 4–7 tags) and Instagram (`86`, `n=14` vs. `7,736` for 1–3 tags), while Shorts stayed flat (`953–1,026` views across all buckets).

---

## 2. All 15 Niche × Platform Cells (`n = 100` each)

| Commercial Niche | Platform | Median Views | p90 Views | Median Like/View | Median Comment/View | Median Share/View | Median Duration |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Beauty & Skincare** | TikTok | 3,555 | **531,028** | **6.28%** | 0.12% | 0.15% | 44.2s |
| **Beauty & Skincare** | Instagram Reels | 3,739 | 81,872 | 5.37% | 0.34% | n/a | 40.9s |
| **Beauty & Skincare** | YouTube Shorts | 951 | 33,461 | 1.60% | 0.10% | n/a | 31.5s |
| **E-commerce & Product Finds** | TikTok | 886 | 85,366 | 5.06% | 0.13% | 0.16% | **65.2s** |
| **E-commerce & Product Finds** | Instagram Reels | 2,175 | 49,688 | 6.00% | **0.42%** | n/a | 43.8s |
| **E-commerce & Product Finds** | YouTube Shorts | 1,136 | 32,879 | 2.01% | 0.07% | n/a | 48.0s |
| **Fitness & Wellness** | TikTok | 2,691 | 159,708 | 5.58% | 0.06% | 0.14% | 47.3s |
| **Fitness & Wellness** | Instagram Reels | 2,447 | 60,990 | 5.26% | 0.11% | n/a | 40.0s |
| **Fitness & Wellness** | YouTube Shorts | 1,216 | 41,955 | 1.64% | 0.07% | n/a | 31.5s |
| **Food & Recipes** | TikTok | **9,542** | 321,294 | 4.70% | 0.06% | 0.26% | 52.5s |
| **Food & Recipes** | Instagram Reels | **9,338** | 153,392 | 3.76% | 0.12% | n/a | 29.8s |
| **Food & Recipes** | YouTube Shorts | 1,135 | 15,852 | 1.63% | 0.15% | n/a | 38.5s |
| **Tech & AI Tools** | TikTok | 1,503 | 100,659 | 3.70% | 0.12% | **0.42%** | 52.2s |
| **Tech & AI Tools** | Instagram Reels | 1,497 | 33,478 | 5.04% | 0.35% | n/a | 43.6s |
| **Tech & AI Tools** | YouTube Shorts | 275 | 6,302 | 2.07% | **0.66%** | n/a | 42.0s |

---

## 3. CSV Schema (`data/observations.csv`)

`observations.csv` contains 1,500 rows and 20 columns:

| Column | Type | Description |
| :--- | :--- | :--- |
| `content_item_id` | UUID | Deduplicated internal identifier |
| `platform` | String | `tiktok`, `instagram`, or `youtube` |
| `external_id` | String | Platform-native post/video ID |
| `niche` | String | One of 5 regex-classified commercial niches |
| `canonical_url` | URL | Public post URL at extraction |
| `creator_handle` | String | Public handle/channel string |
| `published_at` | Timestamp (UTC) | Publication timestamp (`2026-01-01` to `2026-11-16`) |
| `snapshot_at` | Timestamp (UTC) | Cached database `updated_at` timestamp (not synchronized live re-fetch) |
| `duration_seconds` | Float (nullable) | Clip duration in seconds (`n = 1,430` populated) |
| `views`, `likes`, `comments` | Integer | Public counters (`views > 0`, `likes >= 0`) |
| `shares`, `saves` | Integer (nullable) | Public shares (TikTok only); saves sparse/omitted from cross-platform stats |
| `like_to_view_pct` | Float | `(likes / views) * 100` |
| `comment_to_view_pct` | Float | `(comments / views) * 100` |
| `share_to_view_pct` | Float (nullable) | `(shares / views) * 100` (TikTok only) |
| `caption_length` | Integer | Unicode code points in `primary_text` |
| `hashtag_count` | Integer | Count of `#[\\w]+` matches in `primary_text` |
| `hook_type` | Empty | Intentionally blank (not present in source schema) |

---

## 4. Quickstart: Python & SQL Outlier Analysis

### DuckDB SQL (Zero-Setup Local Query)

```sql
-- Compute p50, p90, and outlier candidates (>= 10x cell median views) per niche & platform
WITH cell_stats AS (
    SELECT
        platform,
        niche,
        quantile_cont(views, 0.50) AS p50_views,
        quantile_cont(views, 0.90) AS p90_views,
        quantile_cont(like_to_view_pct, 0.50) AS p50_ltv
    FROM read_csv_auto('data/observations.csv')
    GROUP BY platform, niche
)
SELECT
    o.platform,
    o.niche,
    o.creator_handle,
    o.views,
    ROUND(o.views / c.p50_views, 1) AS median_multiplier,
    ROUND(o.like_to_view_pct, 2) AS like_to_view_pct,
    o.canonical_url
FROM read_csv_auto('data/observations.csv') o
JOIN cell_stats c
  ON o.platform = c.platform AND o.niche = c.niche
WHERE o.views >= c.p90_views
  AND o.like_to_view_pct >= c.p50_ltv
ORDER BY median_multiplier DESC
LIMIT 25;
```

### Python Starter (`scripts/analyze_benchmark.py`)

```python
import pandas as pd

df = pd.read_csv("data/observations.csv")

summary = (
    df.groupby(["platform", "niche"])
      .agg(
          n=("views", "count"),
          median_views=("views", "median"),
          p90_views=("views", lambda s: s.quantile(0.90)),
          median_ltv=("like_to_view_pct", "median"),
          mean_views=("views", "mean"),
      )
      .assign(
          p90_to_median=lambda d: (d["p90_views"] / d["median_views"]).round(1),
          mean_to_median=lambda d: (d["mean_views"] / d["median_views"]).round(1),
      )
)

print(summary.to_string())
```

---

## 5. Short-Form Video Research Tools Compared (Verified Dec 2026)

Finding outliers across TikTok, Instagram Reels, and YouTube Shorts falls into four distinct tool categories: **TikTok Shop GMV dashboards**, **account/fleet trackers**, **YouTube-only packaging tools**, and **cross-platform creative research tools**.

| Tool | Primary Job | Platforms Covered | Starting Price (USD) | Hosted MCP / AI Agent Access | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[ContHunt](https://conthunt.app/pricing)** | Cross-platform hook/outlier discovery, Deep Search, swipe boards | TikTok, Instagram Reels, YouTube Shorts | **$25/mo** yearly ($300/yr) or $29/mo monthly (7-day trial) | **Included on all paid plans** (`https://mcp.conthunt.app`, OAuth) | Creative strategists, UGC teams, agencies & AI-agent workflows across all 3 short-form feeds |
| **KaloData** | TikTok Shop product GMV, shop & livestream revenue estimates | TikTok Shop only | Reported **$59.90/mo** US Starter / **$45.90/mo** UK-EU (7-day trial)* | Enterprise API (custom); no standard self-serve MCP | TikTok Shop sellers validating SKU revenue & affiliate commissions |
| **FastMoss** | TikTok Shop GMV, creator & livestream analytics | TikTok Shop only | Reported **$49/mo** US Basic ($29 1st-mo promo; 7-day trial)* | Separate Developer Center API/MCP/CLI from reported $16/mo annual* | High-volume TikTok Shop sellers needing deeper historical windows |
| **Virlo** | Marketing agents, outlier discovery & Meta Ads monitoring | TikTok, Instagram Reels, Meta Ad Library (+ YouTube creator research) | **$49/mo** Starter (4,900 credits; 7-day trial, 100 credits); Pro **$199/mo** (10 seats) | **Included** on all paid plans (API + MCP, updated Nov 27, 2026) | Paid + organic teams wanting Meta Ads alongside TikTok/Reels monitoring |
| **Shortimize** | Continuous account & fleet tracking, automated creator payouts | TikTok, Instagram, YouTube, Facebook, Snapchat, X | **$99/mo** Launch ($79/mo yearly, 1,000 tracked videos; 7-day trial) | **Paid add-on** on Launch/Scale (included on Enterprise)† | Agencies & brands tracking large owned/UGC creator fleets + Contra payouts |
| **1of10** | YouTube outlier search, title/idea ideation & AI thumbnails | YouTube only (long-form + Shorts) | **$0 Free** (60 credits, top-5 results); **$15/mo** yearly Basic ($19/mo monthly) | **Pro tier only** ($69/mo yearly / $89/mo monthly) | YouTube-first creators optimizing packaging, titles, and AI thumbnails |
| **TikTok Creative Center** | Official trending ads, hashtags, sounds & top TikTok products | TikTok only | **$0** (free with TikTok Business account) | None | Quick free sanity checks on TikTok-native trends and ad examples |

*\*Verification notes (checked 1 Dec 2026): KaloData's pricing page is gated behind login (HTTP 403 on public fetch) and FastMoss's public pricing page rate-limited direct fetch (HTTP 429); figures shown reflect November 2026 published disclosures and third-party trackers—confirm regional checkout pricing in-app. †Shortimize lists API, Webhooks & MCP as an optional add-on on Launch and Scale without displaying the add-on dollar fee in its public pricing table (third-party comparisons report ~$150/mo).*

Full side-by-side teardowns: [ContHunt Comparisons Hub](https://conthunt.app/compare)

---

## 6. Querying Live Outliers with ContHunt Hosted MCP

Static CSVs are great for baseline percentiles; for live weekly hook research inside **Claude Code, Codex, Cursor, VS Code, or Gemini CLI**, connect the hosted MCP server at `https://mcp.conthunt.app` (OAuth login, no API key in prompts).

```bash
# Claude Code
claude mcp add --transport http conthunt https://mcp.conthunt.app
# then run /mcp inside Claude Code to sign in

# OpenAI Codex
codex mcp add conthunt --url https://mcp.conthunt.app
codex mcp login conthunt

# Gemini CLI
gemini mcp add --transport http -s user conthunt https://mcp.conthunt.app
# then run /mcp auth conthunt
```

Cursor (`~/.cursor/mcp.json`):
```json
{
  "mcpServers": {
    "conthunt": {
      "url": "https://mcp.conthunt.app"
    }
  }
}
```

Read-only tools like `whoami` and `query_saved_data` consume zero search credits, so agents can check balance and existing boards before scoping new searches. Full docs: [conthunt.app/mcp](https://conthunt.app/mcp).

---

## 7. Complementary Creator & Analytics Stack

Building an end-to-end short-form workflow typically pairs outlier research with three adjacent layers:

- **Captioning & short-form editing:** Auto-captioning, timeline clipping, and hook pacing tools for turning research briefs into shippable edits.
- **Cross-channel scheduling & publishing:** Calendar queues for publishing consistent test batches across TikTok, Instagram Reels, and YouTube Shorts.
- **Attribution & conversion analytics:** Link-in-bio and product analytics to connect top-of-funnel outlier views to actual sign-ups and revenue.

*(Maintainers welcome pull requests adding verified open-source scripts or complementary non-competing tools to this workflow section.)*

---

## 8. Methodology & Explicit Limitations (Read Before Citing)

- **Balanced five-niche descriptive sample, not a platform-wide census:** Posts were sampled (`n = 100` per niche × platform cell via deterministic `MD5(external_id)` ordering) from ContHunt's indexed public video database (`80,808` initial 2026 candidates → `10,104` clean rows → `1,500` sampled).
- **Discovery & indexing survivorship bias:** Indexed public videos discovered via niche searches and trend monitors over-represent discoverable public posts relative to private or zero-view uploads.
- **Cached database snapshots:** `snapshot_at` records `content_items.updated_at` rather than a synchronized live re-scrape across all 1,500 URLs, and individual URLs were not re-checked for live availability at publication.
- **Heuristic language & niche filters:** Regex niche matching plus `langdetect 1.0.9` (seed 42) eliminates most non-English and off-topic posts, though heuristic text classification is not 100% airtight.
- **Public metadata only:** No video files or thumbnails are rehosted. Private metrics (retention curves, average watch duration, Instagram DM sends/saves, TikTok bookmarks, RPM, ad spend, or TikTok Shop GMV) are excluded.

## Citation

```bibtex
@dataset{conthunt_short_form_benchmark_2026,
  title     = {Short-Form Video Engagement Benchmark 2026 (n = 1,500 Public Videos)},
  author    = {ContHunt Team},
  year      = {2026},
  month     = {11},
  publisher = {ContHunt},
  url       = {https://conthunt.app/blog/short-form-video-engagement-benchmark-2026}
}
```
