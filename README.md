# shinnslist. Open Public Real Estate Datasets (CC-BY 4.0)

Zero-PII, public US county, ZIP code, jurisdiction, and state aggregate datasets compiled from the [shinnslist.](https://shinnslist.com/data-center) real estate intelligence lakehouse across all 50 states plus Washington, DC.

Every dataset in this repository is free to download, analyze, cite, and redistribute under **CC-BY 4.0** with attribution to `shinnslist.` ([https://shinnslist.com/data-center](https://shinnslist.com/data-center)).

## Zero-Setup Classroom & Analysis Lab (Colab + QGIS)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/shinnjr/shinnslist-open-data/blob/main/tutorials/qgis-dead-trail-blight-lab/dead_trail_blight_colab.ipynb)

Skip TIGER shapefile downloads and manual FIPS joins. Use the [QGIS Dead-Trail Blight Lab](tutorials/qgis-dead-trail-blight-lab/README.md) to load one pre-joined, zero-PII US county GeoJSON (`995 KB`, 3,140 counties) directly in QGIS, ArcGIS Online, or Google Colab and pinpoint the 311 land-bank blind-spot counties:

- **Direct GeoJSON URL (3,140 counties, CC-BY 4.0):** `https://raw.githubusercontent.com/shinnjr/shinnslist-open-data/main/tutorials/qgis-dead-trail-blight-lab/us_county_dead_trail_signals.geojson`
- **Accuracy & Falsification Ledger:** 21 of 39 classic "motivated seller" signals failed out-of-sample backtesting across 27.79M parcels, published upfront at [shinnslist.com/accuracy#what-failed](https://shinnslist.com/accuracy#what-failed).

## Canonical Live Snapshot (2026-12-28)

| Metric | Value |
| --- | ---: |
| Live parcel counties (US total) | 2,904 (3,144 total; 2,961 civic-live) |
| Canonical US parcels | 142,955,247 (127,191,434 ML-scored) |
| Vacant land index parcels | 48,141,107 |
| Open dead-trail records | 317,291 (11,577 dissolved-entity + 300,105 estate/trust + private) |
| Zoning-repricing lag parcels | 601,801 across 310 counties (483 Tier 1 confirmed dockets) |
| Rent-tracked buildings | 259,962 across 24,561 cities (420 global rent-ordinance cities) |
| Outdoor basecamp properties | 112,060,222 |
| Unified niche property maps | 616 (604 indexable live) |
| Polygon neighborhoods | 49,410 sellable (49,790 total) |
| GridShock ZIPs / TapWall utilities | 33,827 / 12,818 |
| Live MCP tools / Answers playbooks | 20 / 668 |

## 25 Themed Niche Data Packs (CC-BY 4.0)

In addition to the 9 county/ZIP reference CSVs below, [`data/niche-packs/`](data/niche-packs/README.md) publishes **25 zero-PII, aggregate state and county summary packs** (1,386 state rows, 2,110 county rows, each with `state_summary.csv`, `top_counties.csv`, `datapackage.json`, and `CITATION.cff`):

- **Outdoor & Mineral Niches:** Gem & mineral deposit proximity, critical minerals/lithium/rare earths, Gold Medal trout water, walk-to-crag climbing basecamps, hunting/greenspace/trails, ski/MTB singletrack, private hot springs, airstrips & rail spurs.
- **Atypical Assets & Adaptive Reuse:** 50 atypical real estate asset classes, decommissioned churches/fraternal lodges/VFW halls, industrial relics (grain elevators, sawmills, quarries).
- **Distress, Debt & Housing:** 50-state abandoned/dead-trail index, assumable VA/FHA/USDA loans near 746 military bases, tracked rental buildings & rent caps, NOAA hail & insurance drop risk, corporate landlord portfolios, code violations/probate/pre-foreclosure, seller-finance targets.
- **Land, Energy & Severable Rights:** Western water rights/grazing/timber, wetlands mitigation & conservation tax shields, zoning repricing lag & ADUs, GridShock power sites/substations, cell tower/billboard/air rights, brownfields/carbon pore space, and 34 severable real-asset rights.

Browse all 616 live zero-login maps and free embeddable widgets at **[shinnslist.com/find](https://shinnslist.com/find)**, or query live counts via our remote MCP server at **[shinnslist.com/mcp](https://shinnslist.com/mcp)**.

## Datasets in This Repository (9 Core County/ZIP CC-BY 4.0 Datasets)

| File | Granularity | Rows | Cols | Size | Description |
| --- | --- | ---: | ---: | ---: | --- |
| [`data/us-county-distress-abandoned-tax-signals.csv`](data/us-county-distress-abandoned-tax-signals.csv) | US County + DC | 3,140 | 24 | 231.6 KB | Code violations, tax delinquency, foreclosures, probate, evictions, public land banks, open dead-trail records (abandoned_dissolved_llc_count: 208,028 total combining 11,502 dissolved-entity + 191,010 estate/trust + private), corporate landlords, StormFlip resales, and NOAA hail. |
| [`data/us-county-fema-nri-dams-risk.csv`](data/us-county-fema-nri-dams-risk.csv) | US County + DC | 3,140 | 25 | 522.8 KB | FEMA National Risk Index composite and hazard EAL scores, community resilience, OpenFEMA disaster declarations and PA grants, plus USACE high-hazard and poor-condition dam counts. |
| [`data/us-county-gridshock-tapwall-infrastructure.csv`](data/us-county-gridshock-tapwall-infrastructure.csv) | US County + DC | 3,140 | 25 | 266.6 KB | Power plant retirements (EIA-860M), FERC wholesale rates, data-center moratoriums, municipal water/sewer capacity and CWA enforcement, FEMA disasters, EPA TRI/Superfund, and MuniSuit litigation. |
| [`data/us-county-off-market-property-index.csv.gz`](data/us-county-off-market-property-index.csv.gz) ([uncompressed CSV](https://github.com/shinnjr/shinnslist-open-data/releases/download/v2026.12.26/us-county-off-market-property-index.csv)) | US County + DC | 3,140 | 102 | 464.6 KB | Unified 102-column county benchmark covering parcels, vacant land, distress, zoning, GridShock, TapWall, assumable mortgages, FEMA NRI, USACE dams, HMDA, IRS migration, EPA, and Census 2025 building permits. |
| [`data/us-military-bases-assumable-va-mortgages.csv`](data/us-military-bases-assumable-va-mortgages.csv) | Military Base | 746 | 11 | 82.8 KB | 746 DoD active, guard, and reserve installations paired with nearby VA assumable loans, sub-4% loan counts, and estimated monthly mortgage savings. |
| [`data/us-state-property-tax-zoning-statutory-rules.csv`](data/us-state-property-tax-zoning-statutory-rules.csv) | State + DC | 51 | 10 | 10.6 KB | 51-jurisdiction statutory reference covering tax lien vs. tax deed regimes, interest/penalty caps, redemption windows, ADU preemption, non-disclosure status, hail claim windows, and rent caps. |
| [`data/us-waterfront-private-islands-by-state.csv`](data/us-waterfront-private-islands-by-state.csv) | State + DC | 51 | 7 | 1.6 KB | 51-jurisdiction aggregates of mapped waterfront parcels, vacant waterfront land, distinct islands, island homes, whole private islands, and boat-only island homes. |
| [`data/us-zip-property-grid-insurance-benchmarks.csv.gz`](data/us-zip-property-grid-insurance-benchmarks.csv.gz) ([uncompressed CSV](https://github.com/shinnjr/shinnslist-open-data/releases/download/v2026.12.26/us-zip-property-grid-insurance-benchmarks.csv)) | US 5-Digit ZIP | 34,181 | 15 | 865.1 KB | GridShock power risk tiers, insurance drop risk, NOAA hail counts, sub-4% assumable mortgages, rent-vs-buy ratios, IRS average AGI, and FY2026 HUD SAFMR 2BR rents. |
| [`data/us-zoning-atlas-jurisdictions-adu-metrics.csv`](data/us-zoning-atlas-jurisdictions-adu-metrics.csv) | Jurisdiction | 839 | 9 | 45.0 KB | 839 municipal and county zoning authorities benchmarked by parcel count, ADU allowance share, duplex allowance share, lot-split share, and upzone-gap volume. |

*(The two files above 1 MB uncompressed are stored as `.csv.gz` inside git to keep clones fast; uncompressed CSV copies are attached to the [`v2026.12.26` GitHub Release](https://github.com/shinnjr/shinnslist-open-data/releases/tag/v2026.12.26).)*

### Focused Research Slices (Aviation, State & Metro)

| File | Scope | Description |
| --- | --- | --- |
| [`data/aviation/us_fixed_wing_and_closed_strips_no_heliports.csv.gz`](data/aviation/us_fixed_wing_and_closed_strips_no_heliports.csv.gz) | 24,379 US sites | Fixed-wing and closed airfields nationwide with all 8,229 heliports excluded (OurAirports/FAA). |
| [`data/aviation/us_fixed_wing_strips_by_state_no_heliports.csv`](data/aviation/us_fixed_wing_strips_by_state_no_heliports.csv) | 50 states + DC | State totals of fixed-wing and closed strips with heliports excluded. |
| [`data/aviation/maryland_fixed_wing_and_closed_strips_no_heliports.csv`](data/aviation/maryland_fixed_wing_and_closed_strips_no_heliports.csv) | 216 MD sites | Maryland fixed-wing and closed fields with all 85 heliports excluded. |
| [`data/city-slices/dc_dissolved_entity_zip_summary.csv`](data/city-slices/dc_dissolved_entity_zip_summary.csv) | Washington, DC | Audited ZIP and property-class split separating residential/vacant parcels from commercial and SPV records. |
| [`data/state-slices/wisconsin_hunting_border_counties.csv`](data/state-slices/wisconsin_hunting_border_counties.csv) | 70 WI counties | Private parcels abutting public hunting land across Wisconsin counties. |
| [`data/state-slices/colorado_gold_medal_trout_counties.csv`](data/state-slices/colorado_gold_medal_trout_counties.csv) | 26 CO counties | Colorado parcels on or near Gold Medal trout water (8,737 total). |

Direct raw download URL pattern:
`https://raw.githubusercontent.com/shinnjr/shinnslist-open-data/main/data/<filename>`

Live server-generated endpoints are also served directly from [shinnslist.com/data-center](https://shinnslist.com/data-center):
- `https://shinnslist.com/data-center/download/us-county-property-intelligence-summary.csv`
- `https://shinnslist.com/data-center/download/us-50-state-tax-sale-and-statutory-rules.csv`
- `https://shinnslist.com/data-center/download/us-gridshock-and-data-center-pressure-by-county.csv`
- `https://shinnslist.com/data-center/download/us-tapwall-utility-capacity-and-moratorium-index.csv`
- `https://shinnslist.com/data-center/download/us-sub-4-percent-assumable-mortgages-by-county.csv`
- `https://shinnslist.com/data-center/download/us-stormflip-post-storm-resale-spreads-8-states.csv`
- `https://shinnslist.com/data-center/download/us-off-market-distress-and-dissolved-llc-by-county.csv`
- `https://shinnslist.com/data-center/download/us-housing-affordability-rent-vs-buy-and-investor-share.csv`
- `https://shinnslist.com/data-center/download/us-county-fema-nri-dams-risk.csv`

## Quick Start (Python / pandas)

```python
import pandas as pd

url = "https://raw.githubusercontent.com/shinnjr/shinnslist-open-data/main/data/us-county-fema-nri-dams-risk.csv"
df = pd.read_csv(url, dtype={"fips": str})
print(df.nlargest(10, "fema_nri_eal_usd")[["state", "county_name", "fema_nri_eal_usd", "usace_high_hazard_dams"]])

# pandas reads .csv.gz natively too:
zip_url = "https://raw.githubusercontent.com/shinnjr/shinnslist-open-data/main/data/us-zip-property-grid-insurance-benchmarks.csv.gz"
zdf = pd.read_csv(zip_url, dtype={"zip": str})
```

## Privacy & Data Honesty Disclosures

- **Zero PII:** Strictly geographic and public-entity aggregates. Contains zero homeowner names, zero personal phone numbers, zero email addresses, zero SSNs, and zero unmasked street house numbers.
- **Dead-Trail Column Definition:** In `us-county-distress-abandoned-tax-signals.csv` (snapshot dated 2026-12-26), the column `abandoned_dissolved_llc_count` represents open dead-trail records (`208,028` in that snapshot; `317,291` live nationally as of 2026-12-28 across `11,577` confirmed dissolved-entity, `300,105` estate/trust, and private records). Never cite the combined total solely as dissolved LLCs.
- **Virginia Locality Hold Compliance:** Excludes Rockingham County (FIPS `51165`), Waynesboro City (FIPS `51820`), Harrisonburg City (FIPS `51660`), Covington City (FIPS `51580`), and associated held Virginia ZIPs (`22980`, `24426`, `22801`, `22807`, `24457`, `24474`) pending county parcel-ID reconciliation.
- **Primary Public Sources:** County tax-assessor rolls, US Census Bureau (FY2025 Building Permits, ACS), FFIEC HMDA, IRS SOI Migration & ZIP Income, EIA-860M, FERC EQR, EPA ECHO/NPDES/TRI/Superfund, FEMA National Risk Index & OpenFEMA, USACE National Inventory of Dams & RIBITS, HUD FMR/SAFMR/LIHTC, NOAA Storm Events, and DoD Installations.

## Related Links & Remote MCP Server

- **All 616 Niche Property Maps:** [https://shinnslist.com/find](https://shinnslist.com/find)
- **189 Verified Stats (Brag Book):** [https://shinnslist.com/stats](https://shinnslist.com/stats)
- **Open Data Center:** [https://shinnslist.com/data-center](https://shinnslist.com/data-center)
- **Accuracy & Falsification Ledger (What Failed):** [https://shinnslist.com/accuracy#what-failed](https://shinnslist.com/accuracy#what-failed)
- **Research & Methodology:** [https://shinnslist.com/research](https://shinnslist.com/research)
- **Free Learning Hub (8 Lessons):** [https://shinnslist.com/learn](https://shinnslist.com/learn)
- **Remote MCP Server (20 Live Tools):** [https://shinnslist.com/mcp](https://shinnslist.com/mcp)
- **MCP GitHub Repo:** [https://github.com/shinnjr/shinnslist-mcp](https://github.com/shinnjr/shinnslist-mcp)
- **Refund Policy:** [https://shinnslist.com/refund](https://shinnslist.com/refund)

## Citation (CC-BY 4.0)

Attribution required under CC-BY 4.0: **shinnslist.** ([https://shinnslist.com/data-center](https://shinnslist.com/data-center)). See [`CITATION.cff`](CITATION.cff) for machine-readable citation metadata.

```bibtex
@dataset{shinnslist_open_data_2026,
  title     = {shinnslist. US Open Real Estate, Infrastructure, Distress & Zoning Benchmarks},
  author    = {shinnslist. Research},
  year      = {2026},
  publisher = {shinnslist.},
  url       = {https://shinnslist.com/data-center},
  license   = {CC-BY-4.0}
}
```
