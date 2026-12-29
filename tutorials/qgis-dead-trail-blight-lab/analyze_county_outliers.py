#!/usr/bin/env python3
"""Join shinnslist. CC-BY 4.0 county distress CSV to surface dead-trail clusters.

Uses only the Python standard library (zero external dependencies).
Run from the repository root:
    python3 tutorials/qgis-dead-trail-blight-lab/analyze_county_outliers.py
"""

from __future__ import annotations

import csv
import pathlib
import statistics

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
COUNTY_CSV = REPO_ROOT / "data" / "us-county-distress-abandoned-tax-signals.csv"
PACK_STATES_CSV = (
    REPO_ROOT
    / "data"
    / "niche-packs"
    / "us-abandoned-dead-trail-50-state"
    / "state_summary.csv"
)


def to_int(raw: str) -> int:
    try:
        return int(float(raw)) if raw else 0
    except ValueError:
        return 0


def main() -> None:
    if not COUNTY_CSV.exists():
        raise SystemExit(f"Missing county dataset: {COUNTY_CSV}")

    rows: list[dict[str, object]] = []
    with COUNTY_CSV.open(newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            fips = (r.get("fips") or "").strip().zfill(5)
            parcels = to_int(r.get("total_parcels", ""))
            dead_trail = to_int(r.get("abandoned_dissolved_llc_count", ""))
            code_viol = to_int(r.get("code_violations_count", ""))
            tax_del = to_int(r.get("tax_delinquent_count", ""))
            probate = to_int(r.get("probate_count", ""))
            land_bank = to_int(r.get("land_bank_count", ""))
            if parcels < 5000 or dead_trail <= 0:
                continue
            rate_per_10k = (dead_trail / parcels) * 10_000.0
            rows.append(
                {
                    "fips": fips,
                    "state": r.get("state", ""),
                    "county": r.get("county_name", ""),
                    "parcels": parcels,
                    "dead_trail": dead_trail,
                    "rate_per_10k": rate_per_10k,
                    "code_viol": code_viol,
                    "tax_del": tax_del,
                    "probate": probate,
                    "land_bank": land_bank,
                }
            )

    rates = [float(r["rate_per_10k"]) for r in rows]
    med = statistics.median(rates)
    print(f"Counties with >=5,000 parcels and dead-trail records: {len(rows):,}")
    print(f"Median dead-trail density: {med:.1f} per 10,000 parcels")
    print("\nTop 12 Counties by Dead-Trail Density (per 10,000 parcels):")
    print(
        f"{'FIPS':<6} {'County':<24} {'ST':<3} {'Parcels':>9} "
        f"{'Dead-Trail':>11} {'Per 10k':>8} {'LandBank':>9} {'CodeViol':>9}"
    )
    for r in sorted(rows, key=lambda x: float(x["rate_per_10k"]), reverse=True)[:12]:
        print(
            f"{r['fips']:<6} {str(r['county'])[:23]:<24} {r['state']:<3} "
            f"{int(r['parcels']):>9,} {int(r['dead_trail']):>11,} "
            f"{float(r['rate_per_10k']):>8.1f} {int(r['land_bank']):>9,} "
            f"{int(r['code_viol']):>9,}"
        )

    under_monitored = [
        r for r in rows if int(r["land_bank"]) == 0 and int(r["dead_trail"]) >= 250
    ]
    under_monitored.sort(key=lambda x: float(x["rate_per_10k"]), reverse=True)
    print(
        f"\nBlind-spot counties (250+ dead-trail records, 0 land-bank rows): "
        f"{len(under_monitored):,}"
    )
    for r in under_monitored[:8]:
        print(
            f"  {r['fips']}  {r['county']}, {r['state']}: "
            f"{int(r['dead_trail']):,} records ({float(r['rate_per_10k']):.1f} per 10k parcels)"
        )

    if PACK_STATES_CSV.exists():
        print("\nTop 5 States in Niche Pack (abandoned layer):")
        with PACK_STATES_CSV.open(newline="", encoding="utf-8") as fh:
            st_rows = [
                r for r in csv.DictReader(fh) if r.get("niche_slug") == "abandoned"
            ]
        for r in st_rows[:5]:
            print(
                f"  {r['state']}: {to_int(r['record_count']):,} records "
                f"({r['share_pct']}% share)"
            )


if __name__ == "__main__":
    main()
