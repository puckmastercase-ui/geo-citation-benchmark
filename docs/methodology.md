# Methodology & Anonymization Contract / GEO-Knowhow v1.9 四關三態標準與脫敏口徑

## 1. GEO-Knowhow v1.9: Four-Gate Three-State Evidence Standard

Rather than computing a misleading `0–100` black-box composite score, every round audits four sequential gates and assigns each gate strictly one of three transparent states: **`Passed` (`已达标`)**, **`Gap` (`有缺口`)**, or **`Unknown` (`未知待核`)**. Missing data is never zero-filled.

| Gate | Core Audit Object | Hard Boundaries & Red Lines |
| --- | --- | --- |
| **Gate 1 · Discoverable** (`查得到`) | Page crawlability, indexation, and Search Console impressions/clicks & Query Groups (`>100` tiers) | Unknown referrer splits stay `unknown`; aggregated webmaster stats never replace frozen-prompt tests |
| **Gate 2 · Nominated in Prose** (`正文被提名`) | Separates **citation-only without body nomination** from explicit in-prose nomination and #1 top-pick stability | High mention rate ≠ #1 recommendation; single-run swings up to 66.7% across repeats |
| **Gate 3 · Partitioned & Multi-Source Verifiable** (`分区且多源可核`) | Enforces three-zone governance: **Verifiable Facts / Independent Third-Party Reviews / Commercial Marketing** | Zero source seeding (fabricated authors/sources or disguised fake-independent review sites) |
| **Gate 4 · Organic vs. Commercial Accounting** (`自然与商业分账`) | Tracks organic answers, paid chat ads, e-commerce/affiliate links, and leads in independent denominators | Shopping/affiliate cards never count toward organic GEO visibility |

## 2. Standard 4-Step Execution Loop

1. **Harvest stratified prompts**: Stratify real buyer prompts into Fact / Comparison / Risk-Exclusion / Purchase across `en`, `zh`, and `zh_tw`. Exclude failures/truncations from valid denominators.
2. **Capture multi-engine & quantify uncertainty**: Verify citation availability both at batch level (`citation_available` vs `unknown`) and at per-run 3-state granularity (`cited` = URLs extracted; `opened_miss` = UI search cue present but 0 URLs captured → mark `unknown`, never zero-fill; `no_search` = confirmed zero retrieval triggered → factual `0`), compute #1-pick flip rates (explicitly stating `vs. Round 1` vs `adjacent pairs`), and validate sample power with the [MDE Significance Calculator](https://brandwatchgeo.com/tools/geo-sample-calculator).
3. **Remediate landing pages & partitioned off-site evidence**: Align pages with verified citation morphology (`WebApplication` + `FAQPage` JSON-LD, interactive on-page utility, symmetric `hreflang`, explicit fit/non-fit boundaries) and build authentic third-party/video/media citations matching target engine pools.
4. **Same-condition frozen-set retest**: Vary one major lever per cycle, re-run identical frozen prompts once search windows stabilize, and separate organic vs. commercial business telemetry.

## 3. Sanitization & Privacy Guarantees

- All proprietary client names, competitor brands, and third-party placement vendors from the 6-month Chinese B2B corpus (`n = 23,981` responses, `235,562` normalized citations, `2026-06` – `2026-11`) are strictly allowlist-filtered and mapped to generic aliases (`目标品牌`, `同类竞品 A–I`, `外包渠道商甲/乙/丙`).
- All 4 consumer brands in the `2026-12-03` ~ `2026-12-07` (v2) 168-run Robot Vacuum benchmark (`data/robot-vacuum-168-benchmark.json`) are strictly anonymized as **`头部品牌 A / B / C / D`**, while keeping category (`扫地机器人`) and AI engine telemetry (`Yuanbao`, `Doubao`, `Qianwen`, `DeepSeek`) transparent.
- All vendors in the `2026-12-08` B2B Collaborative SaaS benchmark (`168` sampled / `162` valid after excluding `6` Qianwen refusals/failures, `data/b2b-saas-162-benchmark.json`) are strictly anonymized with explicit positioning context: **`协同厂商 A`** (docs/knowledge-base & `/hc` platform), **`协同厂商 B`** (workflow/approval & manufacturing base), **`协同厂商 C`** (external-customer social messaging), **`协同厂商 D`** (office suite heavy in `/content` SEO articles), plus SEO cite-without-mention reference groups **`传统 OA 厂商 E / G`** and **`项目管理厂商 F`**. Neither real vendor names nor proprietary vendor domains are exposed publicly.
- Raw full-text answers and internal database snapshots are never published in this repository.
- Conversely, `yilibazi.com` serves as our transparent, publicly named 0→1 overseas testbed documented at [https://brandwatchgeo.com/reports/yilibazi-live-log](https://brandwatchgeo.com/reports/yilibazi-live-log).

## 4. Online Interactive Tools

- **v1.9 Four-Gate Three-State Self-Check & Printable A4 Sheet**: [https://brandwatchgeo.com/methodology](https://brandwatchgeo.com/methodology)
- **GEO Sample Size & MDE Significance Calculator**: [https://brandwatchgeo.com/tools/geo-sample-calculator](https://brandwatchgeo.com/tools/geo-sample-calculator)
- **Live Dual-Market Dashboard**: [https://brandwatchgeo.com/](https://brandwatchgeo.com/)
- **English Benchmark Overview**: [https://brandwatchgeo.com/en/](https://brandwatchgeo.com/en/)
