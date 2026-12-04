# Indonesia Real Estate Market Intelligence & Price/m² Analyzer

Automated market research pipeline for **Indonesian residential & commercial real estate** powered by [**Rumah123 Property Scraper**](https://apify.com/reflydev/rumah123-scraper) on Apify.

Calculate **land & building price per square meter (IDR Juta/m²)**, benchmark `SHM` vs. `HGB` inventory across sub-districts, and automatically flag undervalued listings priced below neighborhood medians.

## Quickstart (Run on Sample Dataset First)

Test the valuation script immediately using the included Bandung sample dataset (`data/sample_bandung_properties.csv`)—no API key required:

```bash
pip install -r requirements.txt
python scripts/analyze_price_per_sqm.py --input data/sample_bandung_properties.csv
```

### Sample Benchmark Output

| Area | Listings | Median Price (Juta) | Avg Land Price / m² (Juta) | Avg Bldg Price / m² (Juta) | SHM Share (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Setra Duta** | 2 | 2,415.0 | 23.64 | 18.53 | 100.0% |
| **Dago** | 2 | 5,500.0 | 20.17 | 17.34 | 100.0% |
| **Kota Baru Parahyangan** | 2 | 4,100.0 | 18.27 | 16.57 | 100.0% |
| **Buah Batu** | 2 | 1,670.0 | 14.35 | 14.63 | 50.0% |

## Fetch Live Data from Rumah123.com

1. Create a free Apify account and get your API token from **Apify Console → Settings → Integrations**.
2. Copy `.env.example` to `.env` and paste your `APIFY_API_TOKEN`.
3. Pull fresh listings using [`reflydev/rumah123-scraper`](https://apify.com/reflydev/rumah123-scraper):

```bash
# Detail Mode (100% complete bedrooms, bathrooms, land/building area, certificate & description)
python scripts/fetch_listings.py --location jakarta-selatan --property-type rumah --max-items 100 --output data/live_jaksel.csv

# Run price-per-sqm valuation on live data
python scripts/analyze_price_per_sqm.py --input data/live_jaksel.csv
```

## Why Use `reflydev/rumah123-scraper`?

* **Two Cost-Optimized Modes:** Use **Fast Mode** (`--fast`, `$8.50 / 1,000` listings) for daily price tracking, or **Detail Mode** (`$14.50 / 1,000` listings) for 100% complete specs (`KT`, `KM`, `LT`, `LB`, `SHM`) and property descriptions.
* **Zero Proxy Maintenance:** Indonesian Residential Proxy rotation is built directly into the Actor.
* **No-Code Ready:** Connect directly to **n8n**, **Make**, **Zapier**, or **Google Sheets** via the [Apify Store page](https://apify.com/reflydev/rumah123-scraper).