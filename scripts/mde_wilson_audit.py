#!/usr/bin/env python3
"""Zero-dependency CLI for GEO-Knowhow v1.9 MDE, Wilson 95% CI, and 3-state audit math.

Maintained by AI Brand Watch (https://brandwatchgeo.com/en/ai-visibility-variance-mde).
No third-party packages required (Python 3.8+).

Examples:
    python scripts/mde_wilson_audit.py --baseline 0.50 --n 30 --lift 0.08
    python scripts/mde_wilson_audit.py --hits 6 --completed 24 --no-search 5 --unknown 1
    python scripts/mde_wilson_audit.py --table
"""

from __future__ import annotations

import argparse
import json
import math
import sys

Z_95 = 1.959963984540054  # two-sided alpha = 0.05
Z_80 = 0.8416212335729143  # 80% statistical power


def wilson_ci(k: int, n: int, z: float = Z_95) -> tuple[float, float]:
    """Return bounded Wilson score confidence interval (lower, upper) in [0, 1]."""
    if n <= 0:
        raise ValueError("n must be positive")
    if k < 0 or k > n:
        raise ValueError("k must satisfy 0 <= k <= n")
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half = (z / denom) * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)
    return max(0.0, center - half), min(1.0, center + half)


def mde_two_prop(p: float, n: int, z_alpha: float = Z_95, z_beta: float = Z_80) -> float:
    """Return symmetric two-proportion MDE (absolute fraction, e.g. 0.362 = 36.2pp)."""
    if n <= 0:
        raise ValueError("n must be positive")
    if not (0.0 < p < 1.0):
        raise ValueError("baseline p must be strictly between 0 and 1")
    return (z_alpha + z_beta) * math.sqrt(2.0 * p * (1.0 - p) / n)


def required_n_per_arm(p: float, lift: float, z_alpha: float = Z_95, z_beta: float = Z_80) -> int:
    """Return minimum runs per arm needed to detect absolute lift at given baseline."""
    if not (0.0 < p < 1.0):
        raise ValueError("baseline p must be strictly between 0 and 1")
    if lift <= 0.0 or lift >= 1.0:
        raise ValueError("lift must be strictly between 0 and 1")
    return math.ceil(((z_alpha + z_beta) ** 2) * (2.0 * p * (1.0 - p)) / (lift * lift))


def print_reference_table() -> None:
    ns = [10, 20, 30, 40, 58, 100, 232, 464, 754]
    print("n/arm | MDE @ p=50% | MDE @ p=10% | Wilson 95% CI (0/n)")
    print("------+-------------+-------------+--------------------")
    for n in ns:
        m50 = mde_two_prop(0.50, n) * 100
        m10 = mde_two_prop(0.10, n) * 100
        lo, hi = wilson_ci(0, n)
        print(f"{n:5d} |   ±{m50:5.1f}pp  |   ±{m10:5.1f}pp  | {lo*100:4.1f}% - {hi*100:4.1f}%")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="GEO-Knowhow v1.9 MDE, Wilson 95% CI, and three-state denominator auditor."
    )
    ap.add_argument("--baseline", type=float, default=None, help="Baseline proportion (e.g. 0.50)")
    ap.add_argument("--n", type=int, default=None, help="Valid completed runs per arm")
    ap.add_argument("--lift", type=float, default=None, help="Claimed absolute lift (e.g. 0.08 for +8pp)")
    ap.add_argument("--hits", type=int, default=None, help="Brand hits (k) for Wilson 95% CI")
    ap.add_argument("--completed", type=int, default=None, help="Valid completed runs (denominator)")
    ap.add_argument("--no-search", type=int, default=0, help="Parametric no_search runs (tracked separately)")
    ap.add_argument("--unknown", type=int, default=0, help="Timeout / refused / unknown runs (excluded)")
    ap.add_argument("--table", action="store_true", help="Print standard MDE & Wilson 0/n reference table")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    return ap.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.table:
        print_reference_table()
        return 0

    out: dict = {"standard": "GEO-Knowhow v1.9"}

    if args.baseline is not None and args.n is not None:
        mde = mde_two_prop(args.baseline, args.n)
        out["mde_check"] = {
            "baseline": args.baseline,
            "n_per_arm": args.n,
            "alpha_two_sided": 0.05,
            "power": 0.80,
            "mde_abs": round(mde, 6),
            "mde_pp": round(mde * 100.0, 1),
        }
        if args.lift is not None:
            detected = abs(args.lift) >= mde
            req_n = required_n_per_arm(args.baseline, abs(args.lift))
            out["mde_check"].update(
                {
                    "claimed_lift_abs": args.lift,
                    "claimed_lift_pp": round(args.lift * 100.0, 1),
                    "required_n_per_arm": req_n,
                    "verdict": "DETECTABLE (|lift| >= MDE)" if detected else "NOISE (lift < MDE)",
                }
            )

    if args.hits is not None and args.completed is not None:
        lo, hi = wilson_ci(args.hits, args.completed)
        out["three_state_summary"] = {
            "hits": args.hits,
            "completed_denominator": args.completed,
            "rate_pct": round(args.hits / args.completed * 100.0, 2),
            "wilson_95_ci_pct": [round(lo * 100.0, 2), round(hi * 100.0, 2)],
            "no_search_separate": args.no_search,
            "unknown_excluded_never_zero_filled": args.unknown,
            "total_attempted": args.completed + args.unknown,
        }

    if len(out) == 1:
        print("Provide (--baseline and --n) or (--hits and --completed) or --table.", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(out, indent=2))
        return 0

    if "mde_check" in out:
        mc = out["mde_check"]
        print(
            f"[MDE] baseline={mc['baseline']*100:.1f}% n={mc['n_per_arm']} "
            f"-> MDE = ±{mc['mde_pp']:.1f}pp (alpha=0.05 two-sided, power=80%)"
        )
        if "verdict" in mc:
            print(
                f"      claimed_lift={mc['claimed_lift_pp']:+.1f}pp -> {mc['verdict']} "
                f"(required n/arm = {mc['required_n_per_arm']})"
            )
    if "three_state_summary" in out:
        ts = out["three_state_summary"]
        print(
            f"[3-State] {ts['hits']}/{ts['completed_denominator']} = {ts['rate_pct']:.2f}% "
            f"(Wilson 95% CI: {ts['wilson_95_ci_pct'][0]:.2f}% - {ts['wilson_95_ci_pct'][1]:.2f}%) | "
            f"no_search={ts['no_search_separate']} | unknown_excluded={ts['unknown_excluded_never_zero_filled']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
