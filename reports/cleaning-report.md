# Cleaning Report — Task 1: Clean Transaction Records

## Summary
The fictional retail dataset contained 525 records and 8 fields. The workflow removed 25 exact duplicate copies, quarantined 17 unique records with invalid dates and/or missing unit prices, and accepted 483 records.

## Findings
- 25 exact duplicate rows removed, retaining the first copy.
- 25 order IDs appeared twice (50 rows involved); these repeated pairs were exact duplicates.
- 10 deduplicated records had dates that failed strict YYYY-MM-DD parsing.
- 8 deduplicated records had missing unit_price values.
- One record had both issues, so the unique quarantine count is 17, not 18.
- Category labels were trimmed and standardized to title case.

## Reconciliation
525 input = 25 exact duplicate rows removed + 17 unique quarantined rows + 483 accepted rows.

## Validation
Three tests passed: normal input, empty-input rejection, and invalid returned-flag rejection. See validation-results.csv for expected/observed results and evidence.

## Interpretation and limitations
sales_amount is quantity multiplied by unit_price for non-returned rows; returned rows are assigned zero for this measure. This is not a profit calculation and does not define refund/accounting policy. Invalid dates and missing prices are quarantined rather than guessed or imputed. The dataset is synthetic practice data.
