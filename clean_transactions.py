#!/usr/bin/env python3
"""Reproducible cleaning workflow for the SYNNEX simulated retail dataset."""
from pathlib import Path
import argparse
import pandas as pd

REQUIRED_COLUMNS = ["order_id", "date", "region", "category", "quantity", "unit_price", "unit_cost", "returned"]

def clean_dataframe(raw: pd.DataFrame):
    missing = [c for c in REQUIRED_COLUMNS if c not in raw.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if raw.empty:
        raise ValueError("Input dataset is empty")
    if not raw["quantity"].dropna().gt(0).all():
        raise ValueError("Constraint violation: quantity must be greater than zero")
    if not raw["returned"].dropna().isin([0, 1]).all():
        raise ValueError("Constraint violation: returned must be 0 or 1")

    input_rows = len(raw)
    duplicate_mask = raw.duplicated(keep="first")
    duplicate_count = int(duplicate_mask.sum())
    deduped = raw.loc[~duplicate_mask].copy()

    parsed_dates = pd.to_datetime(deduped["date"], format="%Y-%m-%d", errors="coerce")
    invalid_date = parsed_dates.isna()
    missing_price = deduped["unit_price"].isna()
    quarantine_mask = invalid_date | missing_price

    quarantine = deduped.loc[quarantine_mask].copy()
    quarantine["quarantine_reason"] = [
        "; ".join(reason for reason, condition in [
            ("invalid_date", bool(invalid_date.loc[idx])),
            ("missing_unit_price", bool(missing_price.loc[idx]))
        ] if condition)
        for idx in quarantine.index
    ]

    clean = deduped.loc[~quarantine_mask].copy()
    clean["date"] = parsed_dates.loc[~quarantine_mask].dt.strftime("%Y-%m-%d")
    clean["category"] = clean["category"].astype("string").str.strip().str.title()
    clean["sales_amount"] = (clean["quantity"] * clean["unit_price"]).where(clean["returned"].eq(0), 0.0)

    counts = {
        "input_rows": input_rows,
        "exact_duplicate_rows_removed": duplicate_count,
        "rows_after_exact_deduplication": len(deduped),
        "invalid_date_rows_after_deduplication": int(invalid_date.sum()),
        "missing_unit_price_rows_after_deduplication": int(missing_price.sum()),
        "rows_quarantined_unique": len(quarantine),
        "accepted_clean_rows": len(clean),
    }
    counts["reconciliation_total"] = duplicate_count + len(quarantine) + len(clean)
    return clean, quarantine, counts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/retail-sales-raw.csv")
    parser.add_argument("--output-dir", default="outputs")
    args = parser.parse_args()
    input_path, output_dir = Path(args.input), Path(args.output_dir)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")
    clean, quarantine, counts = clean_dataframe(pd.read_csv(input_path))
    output_dir.mkdir(parents=True, exist_ok=True)
    clean.to_csv(output_dir / "retail-sales-clean.csv", index=False)
    quarantine.to_csv(output_dir / "quarantine-records.csv", index=False)
    pd.DataFrame([{"metric": k, "value": v} for k, v in counts.items()]).to_csv(output_dir / "quality-log.csv", index=False)
    print("Cleaning completed.")
    print(pd.Series(counts).to_string())

if __name__ == "__main__":
    main()
