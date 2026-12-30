# shinnslist. Open Public Real Estate Datasets (CC-BY 4.0)

Zero-PII, public US county, ZIP code, jurisdiction, and state aggregate datasets compiled from the [shinnslist.](https://shinnslist.com/data-center) real estate intelligence lakehouse across all 50 states plus Washington, DC.

Every dataset in this repository is free to download, analyze, cite, and redistribute under **CC-BY 4.0** with attribution to `shinnslist.` ([https://shinnslist.com/data-center](https://shinnslist.com/data-center)).

## Zero-Setup Classroom & Analysis Lab (Colab + QGIS)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/shinnjr/shinnslist-open-data/blob/main/tutorials/qgis-dead-trail-blight-lab/dead_trail_blight_colab.ipynb)

Skip TIGER shapefile downloads and manual FIPS joins. Use the [QGIS Dead-Trail Blight Lab](tutorials/qgis-dead-trail-blight-lab/README.md) to load one pre-joined, zero-PII US county GeoJSON (`995 KB`, 3,140 counties) directly in QGIS, ArcGIS Online, or Google Colab and pinpoint the 311 land-bank blind-spot counties:

- **Direct GeoJSON URL (3,140 counties, CC-BY 4.0):** `https://raw.githubusercontent.com/shinnjr/shinnslist-open-data/main/tutorials/qgis-dead-trail-blight-lab/us_county_dead_trail_signals.geojson`
- **Accuracy & Falsification Ledger (Wave 10):** Across **50 US jurisdictions** (38 priced disclosure + 12 non-disclosure transfer-verified; DE pending FOIA), **561 graded counties**, **51,466,755 clean control parcels**, and **9,351,781 voluntary deed sales indexed**, 22 of 39 classic "motivated seller" signals showed no lift and were demoted (9 proven, 7 provisional, 22 no-lift demoted, 1 prospective-pending). Published upfront at [shinnslist.com/accuracy#what-failed](https://shinnslist.com/accuracy#what-failed).

## Cryptographic Audit & Trust Architecture

Every core backtest claim, prospective holdout list, and global benchmark is independently verifiable with zero PII:

- **One-Command Remote Verifier:**
  ```bash
  curl -sO https://shinnslist.com/whitepapers/verify_shinnslist_proof.py && python3 verify_shinnslist_proof.py --remote
  ```
- **Latest Audit Kit Anchor (`proof-timestamps/2026-12-30/`):** FreeTSA RFC-3161 verified (`Dec 30 09:57:36.485 2026 GMT`, `Verification: OK`) and GitHub-anchored at commit [`8a0942fe`](https://github.com/shinnjr/shinnslist-open-data/commit/8a0942fef674e94e5f64eb8785e922f163e13a57). Contains zero-PII SHA-256 manifests for the 100K-row signals audit kit, 25K-row AVM audit kit, and `verify_shinnslist_proof.py`.
- **Monthly Prospective Scoreboard (`2026-12`):** `1,491,057` frozen prospective parcels across `3,140` counties in `51` jurisdictions, cryptographically committed before outcome maturation with FreeTSA RFC-3161 verification and GitHub anchor commit [`c8c60189`](https://github.com/shinnjr/shinnslist-open-data/commit/c8c601893b9e27a0ac899c1144263971b04c1415). Browse live status at [shinnslist.com/accuracy?view=diligence#prospective-scoreboard](https://shinnslist.com/accuracy?view=diligence#prospective-scoreboard).
- **Global 7+11 Empirical Proof:** `20,332,050` global deeds and transfers (`2,867,420` OOT AVM sales) across 7 parcel-level deed-backtested countries (US, UK, France, Taiwan, Ireland, Singapore, Poland) plus 11 separate regional registry ledgers. Read the report at [shinnslist.com/whitepapers/global-empirical-proof](https://shinnslist.com/whitepapers/global-empirical-proof).
- **Proof & Whitepaper Hubs:** [15 Buy-Type Whitepapers & Master PDF](https://shinnslist.com/whitepapers) | [1-Page Mixer Proof Card](https://shinnslist.com/mixer) | [Global Proof Report](https://shinnslist.com/whitepapers/global-empirical-proof) | [Prospective Scoreboard](https://shinnslist.com/accuracy?view=diligence#prospective-scoreboard)

## Canonical Live Proof Snapshot (2026-12-30)

| Metric | Value |
| --- | ---: |
| Graded US jurisdictions | 50 (38 priced disclosure + 12 non-disclosure; DE pending FOIA) |
| Graded counties / clean control parcels | 561 / 51,466,755 |
| Voluntary deed sales indexed | 9,351,781 |
| Signal audit (39 tested, 180-day window) | 9 proven, 7 provisional, 22 no-lift demoted, 1 prospective-pending |
| Stacked 2+ families vs single family (180d) | 1.57x lift (n=756,607) vs 0.96x (n=2,698,833) = 1.63x multiplier |
| Repeat-sale spread audit (30 states) | 188,821 pairs (median hold 114.0d, gross spread $42,400) |
| Global proof (7+11 markets) | 20,332,050 transfers / 2,867,420 OOT AVM sales |
| Monthly Prospective Scoreboard (2026-12) | 1,491,057 parcels / 3,140 counties / 51 jurisdictions |
| Live parcel counties (US total) | 2,904 (3,144 total; 2,961 civic-live) |
| Canonical US parcels | 142,955,247 (127,191,434 ML-scored) |
| Vacant land index parcels | 48,141,107 |
| Open dead-trail records | 317,291 (11,577 dissolved-entity + 300,105 estate/trust + private) |
| Zoning-repricing lag parcels | 601,801 across 310 counties (483 Tier 1 confirmed dockets) |
| Rent-tracked buildings | 259,962 across 24,561 cities (420 global rent-ordinance cities) |
| Outdoor basecamp properties | 112,060,222 |
| Unified niche property maps | 616 (604 indexable live) |
| Polygon neighborhoods | 49,779 across 2,906 counties (Local Edge Atlas) |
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
- **Virginia Locality Hold Compliance:** Excludes 4 held Virginia localities and associated held Virginia ZIPs pending county parcel-ID reconciliation.
- **Primary Public Sources:** County tax-assessor rolls, US Census Bureau (FY2025 Building Permits, ACS), FFIEC HMDA, IRS SOI Migration & ZIP Income, EIA-860M, FERC EQR, EPA ECHO/NPDES/TRI/Superfund, FEMA National Risk Index & OpenFEMA, USACE National Inventory of Dams & RIBITS, HUD FMR/SAFMR/LIHTC, NOAA Storm Events, and DoD Installations.

## Related Links & Remote MCP Server

- **Whitepapers & Master Backtest PDF:** [https://shinnslist.com/whitepapers](https://shinnslist.com/whitepapers)
- **Global 7+11 Empirical Proof:** [https://shinnslist.com/whitepapers/global-empirical-proof](https://shinnslist.com/whitepapers/global-empirical-proof)
- **Prospective Scoreboard (2026-12):** [https://shinnslist.com/accuracy?view=diligence#prospective-scoreboard](https://shinnslist.com/accuracy?view=diligence#prospective-scoreboard)
- **1-Page Mixer Proof Card:** [https://shinnslist.com/mixer](https://shinnslist.com/mixer)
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
