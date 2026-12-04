import argparse
from pathlib import Path
import pandas as pd


def analyze_market(input_csv: str, report_csv: str) -> None:
    df = pd.read_csv(input_csv)

    df = df[df["price"].notna() & (df["price"] > 0)].copy()
    df["area"] = df["location"].fillna("Unknown").apply(lambda x: x.split(",")[0].strip())

    df["price_juta"] = df["price"] / 1_000_000
    df["land_price_per_sqm_juta"] = df.apply(
        lambda r: round(r["price_juta"] / r["landAreaSqm"], 2)
        if pd.notna(r.get("landAreaSqm")) and r["landAreaSqm"] > 0
        else None,
        axis=1,
    )
    df["building_price_per_sqm_juta"] = df.apply(
        lambda r: round(r["price_juta"] / r["buildingAreaSqm"], 2)
        if pd.notna(r.get("buildingAreaSqm")) and r["buildingAreaSqm"] > 0
        else None,
        axis=1,
    )
    df["is_shm"] = df["certificate"].fillna("").str.upper().eq("SHM")

    summary = (
        df.groupby("area", as_index=False)
        .agg(
            listings=("listingId", "count"),
            median_price_juta=("price_juta", "median"),
            avg_land_sqm=("landAreaSqm", "mean"),
            avg_land_price_sqm_juta=("land_price_per_sqm_juta", "mean"),
            median_land_price_sqm_juta=("land_price_per_sqm_juta", "median"),
            avg_bldg_price_sqm_juta=("building_price_per_sqm_juta", "mean"),
            shm_ratio_pct=("is_shm", lambda s: round(s.mean() * 100, 1)),
        )
        .sort_values(by="avg_land_price_sqm_juta", ascending=False)
    )

    for col in [
        "median_price_juta",
        "avg_land_sqm",
        "avg_land_price_sqm_juta",
        "median_land_price_sqm_juta",
        "avg_bldg_price_sqm_juta",
    ]:
        summary[col] = summary[col].round(2)

    print("\n=== INDONESIA REAL ESTATE PRICE / SQM BENCHMARK (IDR JUTA) ===")
    print(summary.to_string(index=False))

    merged = df.merge(
        summary[["area", "median_land_price_sqm_juta"]],
        on="area",
        how="left",
    )
    merged["discount_vs_area_median_pct"] = (
        (merged["median_land_price_sqm_juta"] - merged["land_price_per_sqm_juta"])
        / merged["median_land_price_sqm_juta"]
        * 100
    ).round(1)

    deals = merged[merged["discount_vs_area_median_pct"] >= 10.0].sort_values(
        by="discount_vs_area_median_pct", ascending=False
    )

    print("\n=== UNDERVALUED LISTINGS (>= 10% BELOW AREA MEDIAN LAND PRICE / M2) ===")
    if deals.empty:
        print("No listings exceeded the 10% discount threshold in this sample.")
    else:
        cols = [
            "listingId",
            "area",
            "priceFormatted",
            "landAreaSqm",
            "land_price_per_sqm_juta",
            "discount_vs_area_median_pct",
            "certificate",
        ]
        print(deals[cols].to_string(index=False))

    out_path = Path(report_csv)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(out_path, index=False, encoding="utf-8-sig")
    print(f"\nBenchmark report exported to: {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze price per square meter from Rumah123 CSV.")
    parser.add_argument("--input", default="data/sample_bandung_properties.csv", help="Input dataset CSV")
    parser.add_argument("--report", default="data/market_benchmark_report.csv", help="Output summary CSV")
    args = parser.parse_args()
    analyze_market(args.input, args.report)