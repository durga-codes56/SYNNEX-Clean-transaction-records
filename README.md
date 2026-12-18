# SYNNEX Data Analyst Internship — Task 1
## Clean Transaction Records

A reproducible data-cleaning project for a **fictional retail profitability practice dataset**. This is not a real client engagement.

## Project deliverables
- `clean_transactions.py` — Python/Pandas cleaning workflow.
- `data/project-data.zip` — contains the supplied original CSV, cleaned CSV, quarantined CSV, and supplied data dictionary.
- `reports/quality-log.csv` — row-count reconciliation and issue counts.
- `reports/validation-results.csv` — three executed validation cases.
- `reports/cleaning-report.md` — findings, decisions, and limitations.

Extract `data/project-data.zip` into the project root before running the script. The archive contains `retail-sales-raw.csv`, `retail-sales-clean.csv`, `quarantine-records.csv`, and `data-dictionary.xlsx`.

## Results
| Measure | Records |
|---|---:|
| Original input | 525 |
| Exact duplicate rows removed | 25 |
| Rows after deduplication | 500 |
| Unique quarantined records | 17 |
| Accepted clean records | 483 |

Reconciliation: **525 = 25 + 17 + 483**.

The 17 quarantined rows comprise 10 invalid-date rows and 8 missing-price rows, with one row in both groups.

## Cleaning decisions
1. Preserve the raw input unchanged.
2. Remove exact duplicate rows only, keeping the first occurrence.
3. Parse dates strictly as `YYYY-MM-DD`; quarantine invalid dates.
4. Quarantine rows with missing `unit_price`; do not impute.
5. Trim category whitespace and standardize labels to title case.
6. Enforce positive quantity and a binary `returned` flag (0 or 1).
7. Calculate `sales_amount = quantity × unit_price` for non-returned rows; use 0 for returned rows.

**Interpretation:** `sales_amount` is not profit. Profitability analysis requires an agreed return policy and other cost assumptions.

## Run locally
Requirements: Python 3.10+ and pandas.

```bash
# Extract data/project-data.zip into the project root first.
python -m pip install pandas
python clean_transactions.py --input retail-sales-raw.csv --output-dir outputs
```

The script writes the clean CSV, quarantine CSV, and quality log to the selected output directory. It does not modify the raw input.

## Validation
Three cases were executed against the same cleaning function:
- T01: valid normal input — accepted with expected sales amount and normalized category.
- T02: empty input — rejected with a clear `ValueError`.
- T03: invalid `returned=2` — rejected by the documented constraint.

See `reports/validation-results.csv` for expected/observed results and evidence.

## Limitations
- Invalid dates and missing prices are quarantined rather than inferred or imputed.
- No profit value is calculated.
- Return treatment is limited to setting the sales measure to zero for returned rows; this does not define accounting revenue or refund policy.
- The dataset is synthetic practice data.

## Repository layout
```
.
├── README.md
├── clean_transactions.py
├── data/
│   └── project-data.zip
└── reports/
    ├── cleaning-report.md
    ├── quality-log.csv
    └── validation-results.csv
```
