# GEO Citation Benchmark (`geo-citation-benchmark`)

**Empirical AI Search & Citation Benchmarks across 8 Engines (Global + China)** — maintained by **[AI Brand Watch (brandwatchgeo.com)](https://brandwatchgeo.com/en)** / **[AI品牌觀察員 · GEO 實測台](https://brandwatchgeo.com/)**.

Instead of placeholder scores or synthetic examples, this repository publishes sanitized JSON telemetry and reproducible structural findings from three multi-engine observation corpora:

- **Global 4-Engine Corpus (`n = 365` baseline answers + `131` Perplexity traces, `236` unique domains)** across `ChatGPT`, `Perplexity`, `Gemini`, and `Bing Copilot`, plus a structural crawl of **36 cited pages** and a transparent 0→1 public testbed (`yilibazi.com`).
- **China 4-Engine Long-Run Corpus (`n = 23,981` answers, `235,562` normalized citations, `2,133` deduplicated placement articles)** across `Doubao`, `Qianwen`, `DeepSeek`, and `Yuanbao` (`2026-06` – `2026-11`, 6 continuous months), strictly anonymized at the export layer.
- **Dual-Industry v1.9 Probing Benchmark (`n = 330` valid answers across Consumer Robot Vacuums `168` + B2B Collaborative SaaS `162/168`)** testing stability, cite-without-nomination loss, and commercial disclosure across the same 4 Chinese engines.

### Quick-Access Interactive Tools, Whitepaper & Services

| Category | Resource |
| --- | --- |
| **GitHub Pages Bilingual Docs Portal** | [https://puckmastercase-ui.github.io/geo-citation-benchmark/](https://puckmastercase-ui.github.io/geo-citation-benchmark/) |
| **GEO Audit Services & Scope Boundaries** | [https://brandwatchgeo.com/en/services](https://brandwatchgeo.com/en/services) ([ZH Edition](https://brandwatchgeo.com/services)) |
| **Named 5-Tool Comparison** (`Otterly.AI` / `Peec AI` / `Profound` / `Semrush` / `Ahrefs` vs. `AI Brand Watch`) | [https://brandwatchgeo.com/en/geo-tools-comparison](https://brandwatchgeo.com/en/geo-tools-comparison) |
| **Variance, Wilson 95% CI & MDE Whitepaper** (reproducible CLI) | [https://brandwatchgeo.com/en/ai-visibility-variance-mde](https://brandwatchgeo.com/en/ai-visibility-variance-mde) · [`scripts/mde_wilson_audit.py`](scripts/mde_wilson_audit.py) |
| **Free AI Crawler & `llms.txt` Checker** | [https://brandwatchgeo.com/en/ai-crawler-checker](https://brandwatchgeo.com/en/ai-crawler-checker) |
| **Free `llms.txt` & AI `robots.txt` Generator** | [https://brandwatchgeo.com/en/llms-txt-generator](https://brandwatchgeo.com/en/llms-txt-generator) · [`scripts/llms_txt_gen.py`](scripts/llms_txt_gen.py) · [Guide](docs/llms-txt-generator.md) |
| **Apify Actor — AI Crawler & `llms.txt` Auditor** | [Run on Apify Store](https://apify.com/brandwatchgeo/geo-citation-benchmark) · [`apify-actor/`](apify-actor/README.md) (RFC 9309 7-bot matrix + 36-page HTML signals) |
| **Free GEO Sample Size & MDE Calculator** | [https://brandwatchgeo.com/en/geo-sample-calculator](https://brandwatchgeo.com/en/geo-sample-calculator) |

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
| **All Engines: Tool vs. Knowledge Prompts** | 28 | **11.9%** | Separate interactive tool landing pages from KB articles |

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

### E. 162-Valid B2B Collaborative SaaS Benchmark & ToC/ToB Contrast (`data/b2b-saas-162-benchmark.json`)

- **Second `GEO-Knowhow v1.9` Industry Probe (`168` sampled / `162` valid answers, `2,887` citations across `524` unique domains; `2026-12-08`, Vendors `A–D` & OA/PM Refs `E–G` anonymized with clear positioning)**:
  - **Gate 1 (Platform Refusal Boundary) = `Gap`**: `DeepSeek`, `Doubao`, and `Yuanbao` hit `42/42`, whereas `Qianwen` drops to `36/42` due to **5 `model_refused` refusals** on competitive prompts touching its ecosystem peer (`协同厂商 B`) + 1 empty collection (`opened_miss = 0` across all 4 engines).
  - **Gate 2 (SEO Content Trap vs. `/hc` Docs) = `Gap`**: After stripping question echo, #1-pick flips vs. Round 1 hit **66.7%** (`Yuanbao`, 8/12) and **58.3%** (`DeepSeek`, 7/12, same-session). URL path anatomy proves why generic SEO articles fail to convert:
    - **`协同厂商 A`** (docs/knowledge-base platform driven by `/hc` help center `148` + `/pricing` + security whitepapers): **79.0%** mention / **46.3%** #1 top pick (`34.5%` on brand-neutral 6 questions), only **8.2%** (`8/98`) cited-without-mention.
    - **`协同厂商 B`** (low-code workflow/approval platform for large org control & manufacturing): **82.7%** mention / **35.2%** #1 top pick (`8.0%` cited-without-mention).
    - **`协同厂商 C`** (external-customer social-messaging SaaS): **74.7%** mention / **4.9%** #1 top pick.
    - **`协同厂商 D`** (office suite heavily seeding `/content` generic SEO guides — `166/204 = 81.4%` in `/content`, only `4` pricing links): **32.1%** mention / **1.2%** #1 top pick (`28.6%` cited-without-mention). Same pattern hits traditional OA/PM reference vendors **`传统 OA 厂商 E`** (`137` links, `44.8%` cited-without-mention) and **`项目管理厂商 F`** (`71` links, **72.5%** cited-without-mention).
  - **Gate 3 & Cross-Engine Isolation = `Passed`**: `94.3%` (`33/35`) cite third-party evidence and `94.3%` (`33/35`) surface broad caution framing (`37.1%` narrow); only **`18.3%`** (`96/524`) domains are cited by ≥2 engines and **`2.9%`** (`15/524`) across all 4 engines. Video/demo anchors drop from ToC `58.3%` to ToB **`40.0%`**.
  - **Gate 4 (B2B Conversion Path Contrast) = `Gap`**: Unlike ToC (`264` affiliate links in Yuanbao), all `2,887` B2B citations carry **`0` e-commerce affiliate links** (excluding `bjd.com.cn` false regex hits); `100.0%` (`23/23`) buyer/channel answers route to official trials, tiered partners (T0/T1), or cloud marketplaces — while explicit commercial disclosure remains **0.0%** (`0/23`, with 1 DeepSeek source conflict-of-interest warning).

---

## 2. Files in This Repository

| Path | Description |
| --- | --- |
| `data/public-showcase.json` | Sanitized telemetry payload powering [brandwatchgeo.com](https://brandwatchgeo.com/) |
| `data/cited-page-anatomy-36.json` | Machine-readable structural signal summary of 36 cited pages |
| `data/robot-vacuum-168-benchmark.json` | Anonymized 168-run 4-engine stability & v1.9 Four-Gate telemetry |
| `data/b2b-saas-162-benchmark.json` | Anonymized 162-valid (168-run) B2B SaaS v1.9 telemetry & ToC/ToB contrast |
| `docs/methodology.md` | **GEO-Knowhow v1.9** Four-Gate Three-State standard & anonymization rules |
| `docs/ai-visibility-variance-mde.md` | Preprint whitepaper on Top-1 flip rates, Wilson 95% CIs, MDE tables & 3-state denominators |
| `docs/llms-txt-generator.md` | Usage, RFC 9309 bot-split matrix, SSRF guard & Apify Actor guide for `llms_txt_gen.py` |
| `scripts/mde_wilson_audit.py` | Zero-dependency Python 3 CLI for MDE significance checks, Wilson 95% CIs & 3-state audits |
| `scripts/llms_txt_gen.py` | Zero-dependency Python 3 CLI converting `sitemap.xml` / URLs into `llms.txt` & AI crawler `robots.txt` split templates (`--block-training`) |
| `apify-actor/` | Deploy-ready Apify Actor (Node 20) auditing RFC 9309 7-bot `robots.txt`, `/llms.txt`, and 36-page citation structural signals |
| `tests/test_clis.py` | Offline unit tests for `llms_txt_gen.py` (incl. SSRF checks) and `mde_wilson_audit.py` |

### CLI Quick Start

```bash
# Generate llms.txt + search-allowed/training-blocked robots.txt from a local sitemap
python scripts/llms_txt_gen.py --sitemap ./sitemap.xml --site-name "Your Site" --out ./llms.txt --robots-out ./robots.txt --block-training

# Check whether "+8pp" on n=30 answers exceeds MDE noise bounds
python scripts/mde_wilson_audit.py --baseline 0.50 --n 30 --lift 0.08

# Run Apify Actor offline self-test (no Apify account required)
node apify-actor/src/main.js --self-test
```

---

## 3. Interactive Tools & Full Reports

- **Monthly Benchmark Archive (All Reports)**: [https://brandwatchgeo.com/reports](https://brandwatchgeo.com/reports)
- **English Benchmark Overview**: [https://brandwatchgeo.com/en](https://brandwatchgeo.com/en)
- **English AI Crawler Readability & llms.txt Checker**: [https://brandwatchgeo.com/en/ai-crawler-checker](https://brandwatchgeo.com/en/ai-crawler-checker)
- **English Free llms.txt & AI robots.txt Generator**: [https://brandwatchgeo.com/en/llms-txt-generator](https://brandwatchgeo.com/en/llms-txt-generator)
- **English GEO Brand Monitoring & AI Tracker Comparison**: [https://brandwatchgeo.com/en/geo-tools-comparison](https://brandwatchgeo.com/en/geo-tools-comparison)
- **English GEO Audit Services, Scope Boundaries & Sample Report**: [https://brandwatchgeo.com/en/services](https://brandwatchgeo.com/en/services)
- **English 0-to-1 GEO Case Study (yilibazi.com, 96 Runs)**: [https://brandwatchgeo.com/en/yilibazi-case-study](https://brandwatchgeo.com/en/yilibazi-case-study)
- **English v1.9 Four-Gate Self-Check & Printable A4 One-Pager**: [https://brandwatchgeo.com/en/methodology](https://brandwatchgeo.com/en/methodology)
- **English AI Visibility Variance, Wilson CIs & MDE Whitepaper**: [https://brandwatchgeo.com/en/ai-visibility-variance-mde](https://brandwatchgeo.com/en/ai-visibility-variance-mde)
- **English GEO Sample Size & MDE Significance Calculator**: [https://brandwatchgeo.com/en/geo-sample-calculator](https://brandwatchgeo.com/en/geo-sample-calculator)
- **AI Crawler Readability & llms.txt Checker (ZH)**: [https://brandwatchgeo.com/tools/ai-crawler-checker](https://brandwatchgeo.com/tools/ai-crawler-checker)
- **Free llms.txt & AI robots.txt Generator (ZH)**: [https://brandwatchgeo.com/tools/llms-txt-generator](https://brandwatchgeo.com/tools/llms-txt-generator)
- **GEO Pricing & Contract Acceptance Checklist (ZH)**: [https://brandwatchgeo.com/guides/geo-pricing-and-audit](https://brandwatchgeo.com/guides/geo-pricing-and-audit)
- **GEO Audit Services, Scope Boundaries & Redacted Sample Report (ZH)**: [https://brandwatchgeo.com/services](https://brandwatchgeo.com/services)
- **v1.9 Four-Gate Self-Check & Printable A4 One-Pager (ZH)**: [https://brandwatchgeo.com/methodology](https://brandwatchgeo.com/methodology)
- **GEO Sample Size & MDE Significance Calculator (ZH)**: [https://brandwatchgeo.com/tools/geo-sample-calculator](https://brandwatchgeo.com/tools/geo-sample-calculator)
- **English B2B SaaS vs ToC 330-Run Benchmark (Anonymized)**: [https://brandwatchgeo.com/en/b2b-saas-benchmark](https://brandwatchgeo.com/en/b2b-saas-benchmark)
- **English 168-Run ToC Benchmark (Anonymized)**: [https://brandwatchgeo.com/en/robot-vacuum-benchmark](https://brandwatchgeo.com/en/robot-vacuum-benchmark)
- **English 36-Page Citation Anatomy**: [https://brandwatchgeo.com/en/cited-page-anatomy](https://brandwatchgeo.com/en/cited-page-anatomy)
- **B2B SaaS 162-Valid v1.9 Four-Gate Benchmark & ToC/ToB Contrast (Anonymized)**: [https://brandwatchgeo.com/reports/b2b-saas-v19-benchmark](https://brandwatchgeo.com/reports/b2b-saas-v19-benchmark)
- **168-Run v1.9 Four-Gate Benchmark Report (Anonymized)**: [https://brandwatchgeo.com/reports/robot-vacuum-v19-benchmark](https://brandwatchgeo.com/reports/robot-vacuum-v19-benchmark)
- **ASoM, 15-Class Source Breakdown & Stage Risk Report**: [https://brandwatchgeo.com/reports/asom-and-source-anatomy](https://brandwatchgeo.com/reports/asom-and-source-anatomy)
- **China 4-Engine 6-Month Shift (`n = 23,981` Answers)**: [https://brandwatchgeo.com/reports/domestic-citation-shift](https://brandwatchgeo.com/reports/domestic-citation-shift)
- **Global 4-Engine Cross-Language & Cross-Intent Isolation**: [https://brandwatchgeo.com/reports/overseas-cross-engine](https://brandwatchgeo.com/reports/overseas-cross-engine)
- **36-Page Citation Anatomy Breakdown (繁/簡中)**: [https://brandwatchgeo.com/reports/cited-page-anatomy](https://brandwatchgeo.com/reports/cited-page-anatomy)
- **Placement Vendor Citation ROI Audit (`2,133` Articles)**: [https://brandwatchgeo.com/reports/vendor-citation-roi](https://brandwatchgeo.com/reports/vendor-citation-roi)
- **Live 0→1 Case Log (`yilibazi.com`)**: [https://brandwatchgeo.com/reports/yilibazi-live-log](https://brandwatchgeo.com/reports/yilibazi-live-log)
- **Raw Machine-Readable Digest**: [https://brandwatchgeo.com/llms-full.txt](https://brandwatchgeo.com/llms-full.txt)

---

## 4. Published Technical Writeups & Cross-References

- **Hashnode (EN #3 — AI Crawler Readability & 36-Page Anatomy)**: [Auditing AI Crawler Readability: RFC 9309 7-Bot Checks, llms.txt & What 36 Cited Pages Actually Share](https://yilibazi.hashnode.dev/auditing-ai-crawler-readability-rfc-9309-7-bot-checks-llms-txt-what-36-cited-pages-actually-share)
- **Hashnode (EN #2 — Wilson 95% CIs, MDE Tables & Python Audit CLI)**: [Auditing AI Search Visibility Without Guessing: Wilson 95% CIs, MDE Tables & a Python CLI](https://yilibazi.hashnode.dev/auditing-ai-search-visibility-without-guessing-wilson-95-cis-mde-tables-a-python-cli)
- **Hashnode (EN #1 — Canonical GEO Tracker Audit)**: [How to Audit GEO Brand Monitoring Tools (Without Falling for 0–100 Scores or Single-Run Variance)](https://yilibazi.hashnode.dev/how-to-audit-geo-brand-monitoring-tools-without-falling-for-0-100-scores-or-single-run-variance)
- **Dev.to (EN #7 — Zero-Dependency `llms.txt` & RFC 9309 Bot-Split CLI)**: [Zero-Dependency Python CLI: Generate llms.txt & Split RFC 9309 AI Search vs. Training Bots](https://dev.to/puckmastercaseui/zero-dependency-python-cli-generate-llmstxt-split-rfc-9309-ai-search-vs-training-bots-1feo)
- **Dev.to (EN #6 — $0–$50/mo Startup AI Visibility Stack & Open-Source CLIs)**: [Tracking AI Search Visibility on a $0–$50/mo Startup Budget: Peec AI vs. Profound vs. Semrush & Open-Source CLIs](https://dev.to/puckmastercaseui/tracking-ai-search-visibility-on-a-0-50mo-startup-budget-peec-ai-vs-profound-vs-semrush--3d9k)
- **Dev.to (EN #5 — Why +8% on 30 Prompts Is Noise + Python CLI)**: [Why "+8% AI Visibility" on 30 Prompts Is Noise — A Zero-Dependency Python CLI for Wilson CIs & MDE](https://dev.to/puckmastercaseui/why-8-ai-visibility-on-30-prompts-is-noise-a-zero-dependency-python-cli-for-wilson-cis-mde-klf)
- **Dev.to (EN #4 — 0-to-1 Case Study & Free AI Crawler / llms.txt Stack)**: [0-to-1 GEO Case Study: 96 Perplexity Runs, 258 ChatGPT Sources & Free AI Crawler / llms.txt Tools](https://dev.to/puckmastercaseui/0-to-1-geo-case-study-96-perplexity-runs-258-chatgpt-sources-and-a-free-ai-crawler-llmstxt-5543)
- **Dev.to (EN #3 — ToC vs. B2B SaaS 330-Prompt Contrast)**: [We Ran 330 AI Search Prompts (ToC Hardware vs B2B SaaS)](https://dev.to/puckmastercaseui/we-ran-330-ai-search-prompts-toc-hardware-vs-b2b-saas-why-seo-blogs-got-204-citations-and-12-mgh)
- **Dev.to (EN #2 — 4-Gate Serial Funnel Architecture)**: [Why We Killed Our 0–100 GEO Score for a 4-Gate Serial Funnel](https://dev.to/puckmastercaseui/why-we-killed-our-0-100-geo-score-for-a-4-gate-serial-funnel-168-run-23981-answer-benchmark-3m7h)
- **Dev.to (EN #1 — 36-Page Citation Anatomy)**: [We Crawled 36 Pages Cited by ChatGPT & Perplexity](https://dev.to/puckmastercaseui/we-crawled-36-pages-cited-by-chatgpt-perplexity-86-had-interactive-forms-median-948-words-4g08)
- **HackMD (繁中 #2 — ToC 168 次 vs B2B SaaS 162 次實測對比)**: [寫了上百篇 SEO 專欄，為什麼 AI 只抓你連結卻把首推給競品？](https://hackmd.io/@puckmastercase-ui/SytQXS_xQx)
- **HackMD (繁中 #1 — GEO 就緒度 6 項自測檢核表)**: [從 36 篇海外實測被引頁拆解出的 GEO 可測量檢核表](https://hackmd.io/@puckmastercase-ui/SJPOUMjyQx)
- **Medium (繁中 #1 — 36 頁實測＋砍掉 0–100 打分表)**: [爬完 36 頁被 ChatGPT 與 Perplexity 引用的網頁後，我們決定砍掉 0–100 的 GEO 打分表](https://medium.com/@puck.mastercase/%E7%88%AC%E5%AE%8C-36-%E9%A0%81%E8%A2%AB-chatgpt-%E8%88%87-perplexity-%E5%BC%95%E7%94%A8%E7%9A%84%E7%B6%B2%E9%A0%81%E5%BE%8C-%E6%88%91%E5%80%91%E6%B1%BA%E5%AE%9A%E7%A0%8D%E6%8E%89-0-100-%E7%9A%84-geo-%E6%89%93%E5%88%86%E8%A1%A8-a8358e8de504)
- **Tencent Cloud Developer (简中 #1 — 纯技术 RFC 9309 / `llms.txt` / MDE)**: [Python 零依赖实践：基于 RFC 9309 解析 AI 爬虫 robots.txt、生成 llms.txt 与 Wilson MDE 样本量校验](https://cloud.tencent.com/developer/article/2822521)
- **Juejin (简中 #1 — 0 预算体检 CLI)**: [0 预算落地 AI 搜索可读性体检：开源 llms.txt 生成 CLI、七爬虫 robots.txt 与 MDE 样本量验算](https://juejin.cn/post/7723417698965553194)
- **Zhihu (简中 #2 — 0 预算体检：`llms.txt` CLI、七爬虫 `robots.txt` 与 MDE 实战)**: [0 预算也能做 AI 搜索可读性体检：开源 llms.txt 生成脚本、七爬虫 robots.txt 模板与 MDE 样本量实战](https://zhuanlan.zhihu.com/p/2120463146120901120)
- **Zhihu (简中 #1 — 330 次实测揭秘「只引不提」陷阱)**: [花了大钱做 SEO 内容却只进 AI 参考区拿不到首推？330 次实测揭秘「只引不提」陷阱](https://zhuanlan.zhihu.com/p/2119947899610186609)

MIT License · Maintained by [AI Brand Watch (`brandwatchgeo.com`)](https://brandwatchgeo.com/).
