import argparse
import pandas as pd
from src.spec_parser import parse_rumah123_specs


def main() -> None:
    parser = argparse.ArgumentParser(description="Lengkapi kolom spesifikasi kosong dari teks listing.")
    parser.add_argument("--input", required=True, help="Path CSV input")
    parser.add_argument("--output", required=True, help="Path CSV output")
    parser.add_argument("--text-cols", nargs="+", default=["title"], help="Nama kolom teks sumber spesifikasi")
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    available_cols = [c for c in args.text_cols if c in df.columns]
    if not available_cols:
        raise ValueError(f"Tidak ada kolom teks yang cocok dari: {args.text_cols}")

    filled_counts = {"landAreaSqm": 0, "buildingAreaSqm": 0, "bedrooms": 0, "bathrooms": 0, "certificate": 0}

    for idx, row in df.iterrows():
        combined_text = " | ".join(str(row[c]) for c in available_cols if pd.notna(row[c]))
        parsed = parse_rumah123_specs(combined_text)

        for col, val in parsed.items():
            if val is not None and (col not in df.columns or pd.isna(df.at[idx, col]) or str(df.at[idx, col]).strip() == ""):
                df.at[idx, col] = val
                filled_counts[col] += 1

    df.to_csv(args.output, index=False)
    print(f"Tersimpan ke: {args.output}")
    print("Jumlah field kosong yang terisi:", filled_counts)


if __name__ == "__main__":
    main()
