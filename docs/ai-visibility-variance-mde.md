# AI Search Visibility Variance, Wilson Confidence Intervals & MDE Guide

> **Preprint / Reproducible Technical Note** — **GEO-Knowhow v1.9**  
> **Canonical Interactive Edition**: [https://brandwatchgeo.com/en/ai-visibility-variance-mde](https://brandwatchgeo.com/en/ai-visibility-variance-mde)  
> **Interactive Calculator**: [https://brandwatchgeo.com/en/geo-sample-calculator](https://brandwatchgeo.com/en/geo-sample-calculator)  
> **Maintained by**: [AI Brand Watch (`brandwatchgeo.com`)](https://brandwatchgeo.com/en) · [Services & Scope](https://brandwatchgeo.com/en/services) · [5-Tool Comparison](https://brandwatchgeo.com/en/geo-tools-comparison)

---

## Abstract

Single-run AI search visibility screenshots and small-sample weekly percentage swings ("+8pp this week!") routinely mistake stochastic model drift for real optimization lift. Using three sanitized, reproducible corpora—**23,981** six-month China answers (`337` cohorts, median `58` runs/week), **330** valid dual-industry v1.9 multi-round answers (`168` Consumer Robot Vacuums + `162/168` valid B2B Collaborative SaaS), and **365+131** global answers—we document observed Top-1 recommendation flip rates, provide closed-form **Wilson score 95% confidence intervals** and **two-proportion MDE tables**, and formalize **three-state denominator exclusions** (`cited / opened_miss / no_search / model_refused`). A zero-dependency Python 3 CLI ([`scripts/mde_wilson_audit.py`](../scripts/mde_wilson_audit.py)) ships alongside this note for immediate verification.

---

## 1. Observed Top-1 Flip Rates (`N_rep` vs. `N_rec`)

Always separate two sample counts:
- **`N_rep`** (repeats of the exact same prompt): quantifies stochastic generation instability and Top-1 flip risk.
- **`N_rec`** (distinct prompts in a buyer intent cluster): quantifies query breadth.

Across 5 consecutive repeats of identical core prompts against Round 1:

| Engine | ToC Flip vs. R1 (`168` runs) | B2B SaaS Flip vs. R1 (`162` valid) | Session Control Note |
| --- | ---: | ---: | --- |
| **Yuanbao** | **66.7%** (`8/12`) | **66.7%** (`8/12`) | Highest volatility; single-run #1 screenshots are unusable |
| **DeepSeek** | 16.7% (`2/12`) | **58.3%** (`7/12`) | Same-session control (`new_chat=False`) |
| **Qianwen** | 25.0% (`3/12`) | Partial (`5` refusals) | Adjacent flips hit `4/12` on ToC |
| **Doubao** | 16.7% (`2/12`) | Low variance | Repeat controls (`>=3x`) still required |

---

## 2. Wilson Score 95% CIs & Two-Proportion MDE Table

Because GEO citation rates frequently sit near `0%` or `10%-20%`, naive Wald intervals collapse to zero width at `0/n` or drop below `0%`. We use bounded Wilson score intervals (`z = 1.959964`) and two-proportion MDE (`alpha = 0.05` two-sided, `power = 80%`):

```text
center = (p + z^2 / (2n)) / (1 + z^2 / n)
half   = (z / (1 + z^2 / n)) * sqrt((p * (1 - p) + z^2 / (4n)) / n)
CI_95  = [max(0, center - half), min(1, center + half)]

MDE_two_prop ≈ (1.96 + 0.8416) * sqrt(2 * p * (1 - p) / n)
```

| Sample per Arm (`n`) | MDE @ `p=50%` | MDE @ `p=10%` | Wilson 95% CI (`0/n`) | Recommended Scope |
| ---: | ---: | ---: | ---: | --- |
| `10` | ±62.6pp | ±37.6pp | `0.0% - 27.8%` | Directional pilot only |
| `20` | ±44.3pp | ±26.6pp | `0.0% - 16.1%` | Spot catastrophic blocks |
| `30` | ±36.2pp | ±21.7pp | `0.0% - 11.4%` | Cannot verify `+8pp` to `+20pp` lift |
| `40` | ±31.3pp | ±18.8pp | `0.0% - 8.8%` | Citation-pool discovery bank |
| **`58`** (1-wk median) | **±26.0pp** | **±15.6pp** | `0.0% - 6.2%` | Single-wave operational check |
| `100` | ±19.8pp | ±11.9pp | `0.0% - 3.7%` | Major redesign validation |
| **`232`** (4-wk agg) | **±13.0pp** | **±7.8pp** | `0.0% - 1.6%` | Standard monthly audit |
| **`464`** (8-wk agg) | **±9.2pp** | **±5.5pp** | `0.0% - 0.8%` | Authority & docs campaigns |
| **`754`** (13-wk qtr) | **±7.2pp** | **±4.3pp** | `0.0% - 0.5%` | Quarterly ~5pp shift detection |

---

## 3. Three-State Denominator Discipline

Never zero-fill blind spots into competitive shares:
- **`cited`**: Completed answer with extractable external citation URLs.
- **`opened_miss`**: Source drawer opened cleanly, confirmed zero matching brand URLs.
- **`no_search`**: Parametric memory answer with no web retrieval (`17/42` runs in ToC Doubao audit; `25 cited` produced `429` URLs and `0 opened_miss`).
- **`model_refused / unknown / timeout`**: Excluded strictly from denominator (`5` Qianwen refusals + `1` empty output in B2B SaaS → valid denominator `36/42`).

---

## 4. Reproduce Locally with `scripts/mde_wilson_audit.py`

```bash
# Audit an agency claim of +8pp on 30 prompts at a 50% baseline
python scripts/mde_wilson_audit.py --baseline 0.50 --n 30 --lift 0.08
# -> [MDE] baseline=50.0% n=30 -> MDE = ±36.2pp (alpha=0.05 two-sided, power=80%)
#    claimed_lift=+8.0pp -> NOISE (lift < MDE) (required n/arm = 614)

# Print 3-state summary with Wilson 95% CI
python scripts/mde_wilson_audit.py --hits 6 --completed 24 --no-search 5 --unknown 1

# Print full reference table
python scripts/mde_wilson_audit.py --table
```

---

## 5. Related Open Tools & Reports

- **Live Whitepaper**: [https://brandwatchgeo.com/en/ai-visibility-variance-mde](https://brandwatchgeo.com/en/ai-visibility-variance-mde)
- **MDE Significance Calculator**: [https://brandwatchgeo.com/en/geo-sample-calculator](https://brandwatchgeo.com/en/geo-sample-calculator)
- **Free AI Crawler & `llms.txt` Checker**: [https://brandwatchgeo.com/en/ai-crawler-checker](https://brandwatchgeo.com/en/ai-crawler-checker)
- **Free `llms.txt` & AI `robots.txt` Generator**: [https://brandwatchgeo.com/en/llms-txt-generator](https://brandwatchgeo.com/en/llms-txt-generator)
- **Named 5-Tool GEO Comparison**: [https://brandwatchgeo.com/en/geo-tools-comparison](https://brandwatchgeo.com/en/geo-tools-comparison)
- **GEO Audit Services & Scope Boundaries**: [https://brandwatchgeo.com/en/services](https://brandwatchgeo.com/en/services)

## Citation (BibTeX)

```bibtex
@misc{aibrandwatch2026mde,
  title  = {AI Search Visibility Variance, Wilson Confidence Intervals, and MDE Sample Size Guide},
  author = {{AI Brand Watch}},
  year   = {2026},
  url    = {https://brandwatchgeo.com/en/ai-visibility-variance-mde},
  note   = {GEO-Knowhow v1.9 empirical benchmark corpus (23,981 answers + 330 v1.9 runs + 365+131 global)}
}
```
