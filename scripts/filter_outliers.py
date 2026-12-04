import argparse
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(description="Filter outlier luas tanah dan harga per m2.")
    parser.add_argument("--input", required=True, help="Path file CSV input")
    parser.add_argument("--output", required=True, help="Path file CSV output bersih")
    parser.add_argument("--max-land-sqm", type=float, default=2000.0, help="Batas atas luas tanah wajar (m2)")
    parser.add_argument("--min-land-price-juta", type=float, default=1.0, help="Batas bawah harga tanah/m2 (Juta IDR)")
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    price_juta = df["price"] / 1_000_000.0
    land_price_juta = price_juta / df["landAreaSqm"]

    is_outlier = (
        df["landAreaSqm"].notna()
        & (df["landAreaSqm"] > args.max_land_sqm)
        & (land_price_juta < args.min_land_price_juta)
    )

    clean_df = df[~is_outlier].copy()
    clean_df.to_csv(args.output, index=False)

    print(f"Total baris awal : {len(df)}")
    print(f"Terdeteksi outlier: {int(is_outlier.sum())}")
    print(f"Tersimpan bersih : {len(clean_df)} -> {args.output}")


if __name__ == "__main__":
    main()
