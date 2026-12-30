# `llms.txt` Generator & RFC 9309 AI Crawler `robots.txt` Split Guide

> Maintained by **[AI Brand Watch (`brandwatchgeo.com`)](https://brandwatchgeo.com/en)** · Free Browser Editions: **[llms.txt Generator](https://brandwatchgeo.com/en/llms-txt-generator)** & **[AI Crawler Readability Checker](https://brandwatchgeo.com/en/ai-crawler-checker)** · Apify Store: **[AI Crawler & `llms.txt` Auditor](https://apify.com/brandwatchgeo/geo-citation-benchmark)**

`scripts/llms_txt_gen.py` is a zero-dependency Python 3 CLI that converts any local `sitemap.xml`, public sitemap URL, or comma-separated URL list into:

1. A concise, section-grouped **`/llms.txt`** Markdown directory ready to publish at your site root.
2. An RFC 9309 **`/robots.txt`** template separating **live AI search retrieval crawlers** from **bulk model-training crawlers**.

---

## 1. CLI Flags & Workflows

| Flag | Default | Description |
| --- | --- | --- |
| `--sitemap` | *(mutually exclusive)* | Local `sitemap.xml` path or public `http(s)` sitemap URL (supports `<urlset>` and nested `<sitemapindex>` up to depth `2`) |
| `--urls` | *(mutually exclusive)* | Comma-separated list of public URLs (offline mode) |
| `--site-name` | Hostname / `My Site` | Top-level `# Heading` in generated `llms.txt` |
| `--summary` | Default index tagline | One-line `>` summary blockquote |
| `--max-urls` | `50` | Cap on deduplicated URLs emitted |
| `--fetch-meta` | `False` | Opt-in fetch of HTML `<title>` and `<meta name="description">` per URL |
| `--out` | stdout | Write generated `llms.txt` to a file path |
| `--robots-out` | *(none)* | Write companion AI crawler `robots.txt` template |
| `--block-training` | `False` | Set `Disallow: /` for `GPTBot`, `ClaudeBot`, `Google-Extended`, and `CCBot` while keeping search bots open |

### Example: Generate `llms.txt` + Split `robots.txt` Locally

```bash
# Offline from a local sitemap.xml (allow AI search, disallow bulk training)
python scripts/llms_txt_gen.py \
  --sitemap ./public/sitemap.xml \
  --site-name "Example SaaS" \
  --summary "Canonical docs, pricing, and free tools for AI answer engines." \
  --out ./public/llms.txt \
  --robots-out ./public/robots.txt \
  --block-training

# Quick offline URL list (no network calls)
python scripts/llms_txt_gen.py \
  --urls "https://example.com/,https://example.com/pricing,https://example.com/docs" \
  --site-name "Example SaaS" \
  --out ./llms.txt
```

---

## 2. Bot Split Matrix (Search Retrieval vs. Model Training)

| Category | Bot Tokens | `--block-training` Off | `--block-training` On |
| --- | --- | --- | --- |
| **Live AI Search & Retrieval** | `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `Googlebot`, `Bingbot` | `Allow: /` | `Allow: /` |
| **Bulk Model Training** | `GPTBot`, `ClaudeBot`, `Google-Extended`, `CCBot` | `Allow: /` | `Disallow: /` |

Always confirm that your CDN or WAF (e.g., Cloudflare Bot Fight Mode) returns `HTTP 200` rather than `403`/challenge pages for `OAI-SearchBot`, `PerplexityBot`, and `Bingbot`—`robots.txt` alone cannot override edge firewall rules.

---

## 3. Built-In SSRF Guard & Safety Limits

Because `--sitemap` and `--fetch-meta` accept remote URLs, `validate_public_url()` enforces strict safety checks before any request and across every HTTP redirect (`_SafeRedirectHandler`):

- Permits only `http://` and `https://` schemes.
- Blocks `localhost`, `*.localhost`, loopback, RFC 1918 private ranges, link-local (including cloud metadata endpoints), multicast, reserved, and unspecified IPs—both on literal IP hosts and after DNS resolution (`socket.getaddrinfo`).
- Caps fetched response payloads at `2 MB` (`MAX_FETCH_BYTES`).
- Ships with offline unit tests (`tests/test_clis.py`) verifying both `<sitemapindex>`/`--block-training` generation and SSRF blocking.

---

## 4. Cloud Batch Runner: Apify Store Actor

Need to audit dozens of URLs on a schedule without running Python locally? Use our free, open-source Apify Actor:

- **Store Listing**: [https://apify.com/brandwatchgeo/geo-citation-benchmark](https://apify.com/brandwatchgeo/geo-citation-benchmark)
- Checks the RFC 9309 **7-bot `robots.txt` matrix** (`OAI-SearchBot`, `GPTBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`, `Googlebot`, `Bingbot`), probes `/llms.txt`, and reports **36-page citation anatomy signals** (`<form>`, JSON-LD types, `FAQPage`, `WebApplication` / `SoftwareApplication`, `hreflang`, word count)—with zero synthetic `0–100` scores.
- Source code and offline self-test live under [`apify-actor/`](../apify-actor/README.md).

---

## 5. Browser Editions & Gate Discipline

- **Free `llms.txt` & AI `robots.txt` Generator (No Login)**: [https://brandwatchgeo.com/en/llms-txt-generator](https://brandwatchgeo.com/en/llms-txt-generator)
- **Live AI Crawler Readability Checker (No Login)**: [https://brandwatchgeo.com/en/ai-crawler-checker](https://brandwatchgeo.com/en/ai-crawler-checker)
- **Why Gate 1 Alone Is Not Enough**: Publishing `/llms.txt` and permitting search bots clears **Gate 1 (Discoverable)** under **GEO-Knowhow v1.9**. Converting citations into in-body recommendations (Gate 2) and measuring change past noise require reproducible sampling—see [`docs/ai-visibility-variance-mde.md`](ai-visibility-variance-mde.md) and [`scripts/mde_wilson_audit.py`](../scripts/mde_wilson_audit.py).

MIT License · [AI Brand Watch (`brandwatchgeo.com`)](https://brandwatchgeo.com/en)
