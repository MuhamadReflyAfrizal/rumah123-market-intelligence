import argparse
import os
from pathlib import Path
import pandas as pd
from apify_client import ApifyClient
from dotenv import load_dotenv

load_dotenv()


def fetch_rumah123(
    location: str,
    property_type: str = "rumah",
    listing_type: str = "dijual",
    max_items: int = 50,
    include_details: bool = True,
    output_path: str = "data/live_listings.csv",
) -> Path:
    token = os.getenv("APIFY_API_TOKEN")
    if not token:
        raise ValueError("Set APIFY_API_TOKEN in your .env file first.")

    client = ApifyClient(token)
    run_input = {
        "listingType": listing_type,
        "propertyType": property_type,
        "location": location,
        "maxItems": max_items,
        "includeDetails": include_details,
    }

    print(f"Running reflydev/rumah123-scraper for '{location}' ({property_type}, maxItems={max_items})...")
    run = client.actor("reflydev/rumah123-scraper").call(run_input=run_input)

    run_id = (run.get("id") if isinstance(run, dict) else getattr(run, "id", None)) or (run.get("data", {}).get("id") if isinstance(run, dict) and isinstance(run.get("data"), dict) else None)
    dataset_id = (run.get("defaultDatasetId") if isinstance(run, dict) else getattr(run, "defaultDatasetId", None)) or (run.get("data", {}).get("defaultDatasetId") if isinstance(run, dict) and isinstance(run.get("data"), dict) else None)
    if dataset_id:
        items = list(client.dataset(dataset_id).iterate_items())
    elif run_id:
        items = list(client.run(run_id).dataset().iterate_items())
    else:
        last_run = client.actor("reflydev/rumah123-scraper").last_run().get() or {}
        items = list(client.dataset(last_run.get("defaultDatasetId", "")).iterate_items())
    if not items:
        raise RuntimeError("No listings returned from dataset.")

    df = pd.DataFrame(items)
    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_file, index=False, encoding="utf-8-sig")

    print(f"Saved {len(df)} properties to {out_file}")
    return out_file


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch Indonesia real estate data via Apify.")
    parser.add_argument("--location", default="bandung", help="City/area slug (e.g. jakarta-selatan, bandung)")
    parser.add_argument("--property-type", default="rumah", help="rumah, apartemen, ruko, tanah")
    parser.add_argument("--listing-type", default="dijual", help="dijual or disewa")
    parser.add_argument("--max-items", type=int, default=50, help="Maximum listings to extract")
    parser.add_argument("--fast", action="store_true", help="Disable detail page scraping (Fast Mode)")
    parser.add_argument("--output", default="data/live_listings.csv", help="Output CSV path")
    args = parser.parse_args()

    fetch_rumah123(
        location=args.location,
        property_type=args.property_type,
        listing_type=args.listing_type,
        max_items=args.max_items,
        include_details=not args.fast,
        output_path=args.output,
    )