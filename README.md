# GEO Citation Benchmark (`geo-citation-benchmark`)

**Empirical AI Search & Citation Benchmarks across 8 Engines (Global + China)** — maintained by **[AI Brand Watch (brandwatchgeo.com)](https://brandwatchgeo.com/en/)** / **[AI品牌觀察員 · GEO 實測台](https://brandwatchgeo.com/)**.

Instead of placeholder scores or synthetic examples, this repository publishes sanitized JSON telemetry and reproducible structural findings from two multi-engine observation corpora:

- **Global 4-Engine Corpus (`n = 365` baseline answers + `131` Perplexity traces, `236` unique domains)** across `ChatGPT`, `Perplexity`, `Gemini`, and `Bing Copilot`, plus a structural crawl of **36 cited pages** and a transparent 0→1 public testbed (`yilibazi.com`).
- **China 4-Engine Corpus (`n = 23,981` answers, `235,562` normalized citations, `2,133` deduplicated placement articles)** across `Doubao`, `Qianwen`, `DeepSeek`, and `Yuanbao` (`2026-06` – `2026-11`, 6 continuous months), strictly anonymized at the export layer.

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

### C. China 4-Engine Divergence, ASoM & Vendor ROI (`data/public-showcase.json`)

- **Brand visibility diverges sharply across 6 continuous months (`2026-06` → `2026-11`)**: `Doubao` peaked at **93.1%** (`2026-08`) and finished at **74.7%** (`2026-11`), while `Qianwen` fell **-40.4pp** from its **84.9%** peak (`2026-07`) to **44.5%** (`2026-11`), trailing `Yuanbao` (**67.9%**) and `DeepSeek` (**66.1%**). Blended averages mask severe engine-level shifts.
- **ASoM weighted share vs. list structure (`n = 9,594` pure industry prompts)**: Target position-weighted ASoM is **28.76%** vs. **21.90%** unweighted (**+6.86pp**), yet ranked-list formatting (`structure_pct`) drops from **66.1%** (`Doubao`) and **49.8%** (`Yuanbao`) to **26.8%** (`Qianwen`, **15.8%** silent exclusion rate) and **2.9%** (`DeepSeek`, 97% prose).
- **Granular 15+ category citations (`n = 235,562`) & stage risk**: Top buckets are `app_store` (**15.0%**), `media` (**14.6%**), `ugc_video` (**9.5%** — **23.0%** inside Doubao vs. &lt;0.5% elsewhere), `wiki_firm` (**7.2%**), and `complaint` (**5.3%** — **8.2%** in DeepSeek), while official brand sites account for only **1.4%–1.8%**. Risk-elimination prompts (`n=939`) show **97.2%** brand presence alongside **36.3%** negative sentiment.
- **Placement volume ≠ AI citations**: Matching `2,133` deduplicated articles against `235,562` citations revealed a **2.4× spread** in citation efficiency across anonymized placement vendors (**27.0%** vs. **18.4%** vs. **11.1%**).

### D. 168-Run Robot Vacuum Stability & v1.9 Four-Gate Benchmark (`data/robot-vacuum-168-benchmark.json`)

- **First complete `GEO-Knowhow v1.9` audit (`n = 168`, 42 structured prompts × 4 China engines; v2 updated `2026-12-03` ~ `2026-12-07` with Doubao drawer citations, Brands A–D anonymized)**:
  - **Gate 1 (Discoverable) = `Passed`**: `168/168` valid answers across all 4 engines. Using per-run **3-state observability** (`cited / opened_miss / no_search`), `Doubao` yielded **`429` drawer URLs across `25 cited` runs (`0 opened_miss`, `17 no_search`)** — never conflating missing web retrieval with scraper failures or zero-filling blind spots.
  - **Gate 2 (Nominated in Prose) = `Gap`**: #1-pick flips vs. Round 1 across 5 identical repeats hit **66.7%** (`Yuanbao`, 8/12; adjacent `10/12`), **25.0%** (`Qianwen`, 3/12; adjacent `4/12`), **16.7%** (`Doubao`, 2/12; adjacent `3/12`), and **16.7%** (`DeepSeek`, 2/12 same-session `new_chat=False`). Brand D gets mentioned in **66.1%** (`111/168`) of answers yet wins #1 only **2.4%** (`4/168`, `0.0%` on Doubao & DeepSeek), and both `Yuanbao` and `Doubao` (`93.3%` official brand ecosystem citation hit in Module B) show *citation URL present without balanced body nomination*.
  - **Gate 3 (Partitioned & Multi-Source Verifiable) = `Passed`**: **94.4%** (`34/36`) cite independent teardown / consumer-association evidence and **61.1%** (`22/36`) disclose non-fit limitations (`77.8%` under broad self-claim caution detection).
  - **Gate 4 (Organic vs. Commercial Split) = `Gap`**: Purchase/comparison prompts trigger e-commerce/channel funnels in **100.0%** (`24/24`) of answers with **0.0%** (`0/24`) strict explicit ad/commission disclosure (after correcting a v1 substring false positive on `"合作"`). `Yuanbao` packs `264` commerce-directory/affiliate URLs, whereas `Doubao` pulls short video (`53.1%`), official brand domains incl. overseas subdomains (`26.8%`), `.gov.cn` subsidy/consumer pages (`4.2%`), and `0` affiliate links.

---

## 2. Files in This Repository

| Path | Description |
| --- | --- |
| `data/public-showcase.json` | Sanitized telemetry payload powering [brandwatchgeo.com](https://brandwatchgeo.com/) |
| `data/cited-page-anatomy-36.json` | Machine-readable structural signal summary of 36 cited pages |
| `data/robot-vacuum-168-benchmark.json` | Anonymized 168-run 4-engine stability & v1.9 Four-Gate telemetry |
| `docs/methodology.md` | **GEO-Knowhow v1.9** Four-Gate Three-State standard & anonymization rules |

---

## 3. Interactive Tools & Full Reports

- **English Benchmark Overview**: [https://brandwatchgeo.com/en/](https://brandwatchgeo.com/en/)
- **v1.9 Four-Gate Self-Check & Printable A4 One-Pager**: [https://brandwatchgeo.com/methodology](https://brandwatchgeo.com/methodology)
- **GEO Sample Size & MDE Significance Calculator**: [https://brandwatchgeo.com/tools/geo-sample-calculator](https://brandwatchgeo.com/tools/geo-sample-calculator)
- **168-Run v1.9 Four-Gate Benchmark Report (Anonymized)**: [https://brandwatchgeo.com/reports/robot-vacuum-v19-benchmark](https://brandwatchgeo.com/reports/robot-vacuum-v19-benchmark)
- **ASoM, 15-Class Source Breakdown & Stage Risk Report**: [https://brandwatchgeo.com/reports/asom-and-source-anatomy](https://brandwatchgeo.com/reports/asom-and-source-anatomy)
- **36-Page Citation Anatomy Breakdown (繁/簡中)**: [https://brandwatchgeo.com/reports/cited-page-anatomy](https://brandwatchgeo.com/reports/cited-page-anatomy)
- **Live 0→1 Case Log (`yilibazi.com`)**: [https://brandwatchgeo.com/reports/yilibazi-live-log](https://brandwatchgeo.com/reports/yilibazi-live-log)
- **Raw Machine-Readable Digest**: [https://brandwatchgeo.com/llms-full.txt](https://brandwatchgeo.com/llms-full.txt)

MIT License · Maintained by [AI Brand Watch (`brandwatchgeo.com`)](https://brandwatchgeo.com/).
