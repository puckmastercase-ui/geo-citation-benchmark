# AI Crawler Readability, `robots.txt` & `llms.txt` Auditor (Apify Actor)

> **Live on Apify Store**: [https://apify.com/brandwatchgeo/geo-citation-benchmark](https://apify.com/brandwatchgeo/geo-citation-benchmark) · **Publisher Profile**: [https://apify.com/brandwatchgeo](https://apify.com/brandwatchgeo)

Audit any list of public URLs for **GEO-Knowhow v1.9 Gate 1 Discoverability** — with **zero synthetic 0–100 scores** and strict SSRF protection:

1. **RFC 9309 `robots.txt` 7-Bot Matrix**: Checks `OAI-SearchBot`, `GPTBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`, `Googlebot`, and `Bingbot` independently on each URL path.
2. **`/llms.txt` Root Probe**: Verifies HTTP status, presence, and byte length.
3. **36-Page Citation Anatomy Signals**: Measures static HTML word count, interactive `<form>` presence, JSON-LD types, `FAQPage`, `WebApplication` / `SoftwareApplication`, and `hreflang` count (grounded in our empirical crawl of 36 pages cited by ChatGPT & Perplexity — see [geo-citation-benchmark](https://github.com/puckmastercase-ui/geo-citation-benchmark)).

## Free Browser Edition & Companion CLIs

- **Interactive Browser Checker (no login)**: [https://brandwatchgeo.com/en/ai-crawler-checker](https://brandwatchgeo.com/en/ai-crawler-checker)
- **Free `llms.txt` & AI `robots.txt` Generator**: [https://brandwatchgeo.com/en/llms-txt-generator](https://brandwatchgeo.com/en/llms-txt-generator)
- **GEO Sample Size & MDE Calculator**: [https://brandwatchgeo.com/en/geo-sample-calculator](https://brandwatchgeo.com/en/geo-sample-calculator)

## Deploy via GitHub on Apify Console

1. Open [console.apify.com](https://console.apify.com/) → **Actors** → **Create new** → **Link Git repository**.
2. Point to `https://github.com/puckmastercase-ui/geo-citation-benchmark` with root folder `apify-actor`.
3. Build and run with `{ "urls": ["https://brandwatchgeo.com/en/ai-crawler-checker"], "checkLlmsTxt": true }`.

## Offline Self-Test

```bash
node src/main.js --self-test
```

MIT License · Maintained by [AI Brand Watch (`brandwatchgeo.com`)](https://brandwatchgeo.com/en).
