# QGIS & Python Lab: Finding Under-Monitored Dead-Trail Property Clusters

This 10-minute lab uses real, zero-PII CC-BY 4.0 data from this repository to answer a practical civic planning question: **which US counties have the highest density of stalled estate and dissolved-LLC ("dead-trail") properties without a local land bank tracking them?**

## Why This Matters
Simple CSV cleaning is easy with AI today. What stays hard is normalizing 2,904 county GIS/assessor schemas, cross-matching state Secretary of State entity registries against tax rolls, and testing which public-record signals actually predict future sales (we publish the 21 of 39 signals that failed at [shinnslist.com/accuracy#what-failed](https://shinnslist.com/accuracy#what-failed)).

## 1. Run the Zero-Dependency Tabular Baseline (Python)
From the root of this repository:

```bash
python3 tutorials/qgis-dead-trail-blight-lab/analyze_county_outliers.py
```

The script normalizes `data/us-county-distress-abandoned-tax-signals.csv` by parcel count (to avoid mistaking population size for blight rate), prints the top counties per 10,000 parcels, and flags counties with 250+ dead-trail records and zero tracked land-bank parcels.

## 2. Map It in QGIS (Join on 5-Digit County `FIPS`)
1. Download US Census TIGER/Line county boundaries (`cb_2023_us_county_5m.zip`) and load the `.shp` into QGIS.
2. Add `data/us-county-distress-abandoned-tax-signals.csv` via **Layer -> Add Layer -> Add Delimited Text Layer** (no geometry, `CSV`).
3. Ensure `fips` loads as **String** (5 digits with leading zeros, e.g., `02020`). If your spreadsheet tool stripped leading zeros, create a virtual field: `lpad(to_string("fips"), 5, '0')`.
4. Open the Census county layer **Properties -> Joins -> +**:
   - Join layer: `us-county-distress-abandoned-tax-signals`
   - Join field: `fips`
   - Target field: `GEOID`
5. Open **Symbology -> Graduated** and use the expression:
   ```sql
   CASE
     WHEN "us-county-distress-abandoned-tax-signals_total_parcels" >= 5000
     THEN ("us-county-distress-abandoned-tax-signals_abandoned_dissolved_llc_count" * 10000.0)
          / "us-county-distress-abandoned-tax-signals_total_parcels"
     ELSE NULL
   END
   ```
6. Classify with **Natural Breaks (Jenks)** and filter `"land_bank_count" = 0` to isolate high-density counties that lack an indexed land bank.

## 3. Suggested Student Extensions
- **Compare raw counts vs. normalized rates:** Why do counties with modest total populations jump to the top once divided by `total_parcels`?
- **Audit data-coverage bias:** Which states show sudden zero columns (non-reporting or county-level record holds) vs. genuine low counts?
- **Check empirical lift:** Pair your map with the raw backtest verification CSV at [shinnslist.com/api/proof/verification.csv](https://shinnslist.com/api/proof/verification.csv) and inspect why explicit heirs' / fractional-title parcels sell at just `0.07x` the baseline 180-day rate across 27 states.

## License & Attribution
CC-BY 4.0. Attribute with a link to `https://shinnslist.com/data-center`.
