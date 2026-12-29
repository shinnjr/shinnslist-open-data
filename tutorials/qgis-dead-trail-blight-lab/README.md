# QGIS & Python Lab: Finding Under-Monitored Dead-Trail Property Clusters

This 10-minute lab uses real, zero-PII CC-BY 4.0 data from this repository to answer a practical civic planning question: **which US counties have the highest density of stalled estate and dissolved-LLC ("dead-trail") properties without a local land bank tracking them?**

## Zero-Setup 1-Click Start
Skip manual Census TIGER downloads, FIPS text formatting, and CSV joins:

1. **Open directly in Python (Google Colab, zero install):**
   [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/shinnjr/shinnslist-open-data/blob/main/tutorials/qgis-dead-trail-blight-lab/dead_trail_blight_colab.ipynb)
2. **Drag-and-drop straight into QGIS or ArcGIS Online (pre-joined US county GeoJSON, 995 KB, 3,140 counties):**
   `https://raw.githubusercontent.com/shinnjr/shinnslist-open-data/main/tutorials/qgis-dead-trail-blight-lab/us_county_dead_trail_signals.geojson`
   - Already includes `fips` (5-digit text), `st` (state), `name` (county), `parcels` (total parcels), `dt` (dead-trail records), `lb` (land-bank rows), `r10k` (dead-trail per 10,000 parcels), and `bs` (`1` = 250+ dead-trail records and zero tracked land-bank rows).
   - Just add it as a Vector Layer (QGIS) or Layer from URL (ArcGIS Online) and style by `r10k`.

## Why This Matters
Simple CSV cleaning is easy with AI today. What stays hard is normalizing 2,904 county GIS/assessor schemas, cross-matching state Secretary of State entity registries against tax rolls, and testing which public-record signals actually predict future sales (we publish the 21 of 39 signals that failed at [shinnslist.com/accuracy#what-failed](https://shinnslist.com/accuracy#what-failed)).

## Alternative: Local Zero-Dependency Python Script
From the root of this repository:

```bash
python3 tutorials/qgis-dead-trail-blight-lab/analyze_county_outliers.py
```

The script normalizes `data/us-county-distress-abandoned-tax-signals.csv` by parcel count (to avoid mistaking population size for blight rate), prints the top counties per 10,000 parcels, and flags counties with 250+ dead-trail records and zero tracked land-bank parcels.

## Optional: Manual FIPS-Join Exercise (For Students Practicing Joins)
If you want students to practice manual shapefile joins:
1. Load Census TIGER/Line county polygons (`cb_2024_us_county_500k.zip`) and `data/us-county-distress-abandoned-tax-signals.csv` (`fips` as 5-digit text).
2. Join `fips` -> `GEOID` and compute `("abandoned_dissolved_llc_count" * 10000.0) / "total_parcels"` for counties with `total_parcels >= 5000`.
3. Filter `"land_bank_count" = 0` to isolate high-density counties without an indexed land bank.

## Suggested Student Extensions
- **Compare raw counts vs. normalized rates:** Why do counties with modest total populations jump to the top once divided by `total_parcels`?
- **Audit data-coverage bias:** Which states show sudden zero columns (non-reporting or county-level record holds) vs. genuine low counts?
- **Check empirical lift:** Pair your map with the raw backtest verification CSV at [shinnslist.com/api/proof/verification.csv](https://shinnslist.com/api/proof/verification.csv) and inspect why explicit heirs' / fractional-title parcels sell at just `0.07x` the baseline 180-day rate across 27 states.

## License & Attribution
CC-BY 4.0. Attribute with a link to `https://shinnslist.com/data-center`.
