# GEO Citation Benchmark (`geo-citation-benchmark`)

**Empirical AI Search & Citation Benchmarks across 8 Engines (Global + China)** — maintained by **[AI Brand Watch (brandwatchgeo.com)](https://brandwatchgeo.com/en/)** / **[AI品牌觀察員 · GEO 實測台](https://brandwatchgeo.com/)**.

Instead of placeholder scores or synthetic examples, this repository publishes sanitized JSON telemetry and reproducible structural findings from two multi-engine observation corpora:

- **Global 4-Engine Corpus (`n = 365` baseline answers + `131` Perplexity traces, `236` unique domains)** across `ChatGPT`, `Perplexity`, `Gemini`, and `Bing Copilot`, plus a structural crawl of **36 cited pages** and a transparent 0→1 public testbed (`yilibazi.com`).
- **China 4-Engine Corpus (`n = 15,828` answers, `135,830` normalized citations, `1,961` deduplicated placement articles)** across `Doubao`, `Qianwen`, `DeepSeek`, and `Yuanbao` (`2026-06` – `2026-09`), strictly anonymized at the export layer.

---

## 1. Key Findings at a Glance / 核心實測結論一覽

### A. Anatomy of 36 Globally Cited Pages (`data/cited-page-anatomy-36.json`)

| Page Signal | Share of Cited Pages | 實戰解讀 |
| --- | ---: | --- |
| **Has `<form>` / interactive input** | **86%** | 頁內可輸入試算或查詢，遠勝純靜態文字 |
| **JSON-LD structured data** | **81%** | 結構化資料幾乎是海外 AI 引用池入場券 |
| **Interactive on-page tool** | **78%** | 「當場算出結果」強於單純概念講解 |
| **Visible FAQ section in HTML** | **75%** | 正文可見 FAQ 直接提高答案摘要抽取率 |
| **`WebApplication / SoftwareApplication`** | **67%** | 明確向 AI 宣告這是一頁可用工具，而非普通網誌 |
| **Symmetric `hreflang` links** | **56%** | 對稱多語系標註防止跨語版頁面彼此孤立 |
| **`FAQPage` JSON-LD** | **53%** | 與頁面可見 FAQ 一一對應 |
| **`Article` schema only** | 19% | 工具類提問下，純文章站並不佔優 |
| **Median word count** | **948 words** | **不需要盲寫 3,000 字長文** |

### B. Cross-Language & Cross-Intent Isolation (Jaccard Overlap)

| Comparison Pair | Shared Domains | Jaccard Overlap | Takeaway |
| --- | ---: | ---: | --- |
| **ChatGPT EN vs. ZH-TW** | 7 | **18.9%** | Do not rely on machine translation alone |
| **Perplexity EN vs. ZH** | 10 | **18.2%** | Perplexity averages **19.6 citations** in ZH-TW |
| **All Engines: Tool vs. Knowledge Prompts** | 28 | **11.6%** | Separate interactive tool landing pages from KB articles |

### C. China 4-Engine Divergence & Vendor ROI (`data/public-showcase.json`)

- **Brand visibility diverges sharply across engines (`2026-06` → `2026-09`)**: `Doubao` rose from **72.9%** to **91.4%**, while `DeepSeek` dropped from **81.1%** to **62.2%**. Reporting a blended average hides a ~30pp split.
- **Official brand sites account for only `0.8%`** (`1,084 / 135,830`) of citations; **99.2%** come from third-party media, social communities, comparison rankings, and complaint/risk pages.
- **Placement volume ≠ AI citations**: Matching `1,961` deduplicated articles against `135,830` citations revealed over a **4× spread** in citation efficiency across anonymized placement vendors (**21.8%** vs. **14.6%** vs. **5.0%**).

---

## 2. Files in This Repository

| Path | Description |
| --- | --- |
| `data/public-showcase.json` | Sanitized telemetry payload powering [brandwatchgeo.com](https://brandwatchgeo.com/) |
| `data/cited-page-anatomy-36.json` | Machine-readable structural signal summary of 36 cited pages |
| `docs/methodology.md` | Measurement workflow and strict anonymization rules |

---

## 3. Interactive Tools & Full Reports

- **English Benchmark Overview**: [https://brandwatchgeo.com/en/](https://brandwatchgeo.com/en/)
- **Interactive 6-Point GEO Readiness Self-Check**: [https://brandwatchgeo.com/methodology](https://brandwatchgeo.com/methodology)
- **36-Page Citation Anatomy Breakdown (繁/簡中)**: [https://brandwatchgeo.com/reports/cited-page-anatomy](https://brandwatchgeo.com/reports/cited-page-anatomy)
- **Live 0→1 Case Log (`yilibazi.com`)**: [https://brandwatchgeo.com/reports/yilibazi-live-log](https://brandwatchgeo.com/reports/yilibazi-live-log)
- **Raw Machine-Readable Digest**: [https://brandwatchgeo.com/llms-full.txt](https://brandwatchgeo.com/llms-full.txt)

MIT License · Maintained by [AI Brand Watch (`brandwatchgeo.com`)](https://brandwatchgeo.com/).
