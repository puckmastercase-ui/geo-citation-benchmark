# Methodology & Anonymization Contract / 方法論與脫敏口徑

## 1. Measurable 4-Step GEO Loop

1. **Harvest real prompts**: Collect actual buyer/developer queries from Google/Bing Autocomplete and Search Console queries instead of inventing keyword lists. Label prompts by language (`en`, `zh`, `zh_tw`) and intent (`tool` vs. `kb`).
2. **Browser-level multi-engine capture**: Record raw answers and extracted citation URLs across global engines (`ChatGPT`, `Perplexity`, `Gemini`, `Bing Copilot`) and domestic Chinese engines (`Doubao`, `Qianwen`, `DeepSeek`, `Yuanbao`). Treat small subsets (`n < 30`) explicitly as observational.
3. **Audit gap vs. cited morphology**: Compare target landing pages against the structural signals of cited pages (`WebApplication` + `FAQPage` JSON-LD, interactive on-page calculator/checker, symmetric `hreflang`, and external editorial/media citations).
4. **Frozen-set retest**: Re-run the exact same frozen prompt set 7–14 days after technical fixes or off-site entity/backlink updates alongside Search Console and IndexNow tracking.

## 2. Sanitization & Privacy Guarantees

- All proprietary client names, competitor brands, and third-party placement vendors from the 6-month Chinese B2B corpus (`n = 23,981` responses, `235,562` normalized citations, `2026-06` – `2026-11`) are strictly allowlist-filtered and mapped to generic aliases (`目标品牌`, `同类竞品 A–I`, `外包渠道商甲/乙/丙`).
- Raw full-text answers and internal database snapshots are never published in this repository. Only pre-aggregated JSON metrics are distributed in `data/public-showcase.json`.
- Conversely, `yilibazi.com` serves as our transparent, publicly named 0→1 overseas testbed documented at [https://brandwatchgeo.com/reports/yilibazi-live-log](https://brandwatchgeo.com/reports/yilibazi-live-log).

## 3. Online Interactive Tools

- **6-Point GEO Readiness Self-Check**: [https://brandwatchgeo.com/methodology](https://brandwatchgeo.com/methodology)
- **Live Dual-Market Dashboard**: [https://brandwatchgeo.com/](https://brandwatchgeo.com/)
- **English Benchmark Overview**: [https://brandwatchgeo.com/en/](https://brandwatchgeo.com/en/)
