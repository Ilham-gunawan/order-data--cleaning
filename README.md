# Order Data Cleaning & Anonymization (Dummy Data)

A practice project that cleans a messy raw order dataset with Python and pandas, anonymizes personal data, and exports a clean Excel report.

> **Note:** All data in this project is dummy/fictional.

## Raw Data Issues
`data_pesanan_kotor.csv` has 158 rows with:
- 8 duplicate rows
- 52 missing values across several columns
- 3 invalid quantities (2 with value ≤ 0, 1 with value > 100)
- Dates in 3 different formats (`2026-06-07`, `20/08/2026`, `July 23, 2026`)
- Prices stored as text with currency formatting (e.g. `Rp 15.000`)
- Phone numbers in mixed formats (`+62 ...`, dashes, spaces)
- Invalid emails
- Inconsistent text casing and payment method labels

## Cleaning Steps
1. Removed duplicates (158 → 150 rows)
2. Trimmed whitespace and standardized text casing
3. Converted prices to numeric (removed `Rp`, spaces, and thousand separators)
4. Parsed each date format separately and standardized to `YYYY-MM-DD`
5. Normalized phone numbers (`+62` → `0`) and unified payment method labels
6. Flagged invalid emails as `No Email`
7. Set invalid quantities to missing
8. Filled missing values: median per product for `price`, overall median for `quantity`, and placeholders for text columns and unknown dates
9. Anonymized personal data: email domains replaced with `@example.com`, phone numbers partially masked
10. Exported the result to Excel

## Data Quality Notes
- **Date parsing:** an early version used `dayfirst=True` on all dates, which silently swapped day and month on ISO dates (e.g. `2026-06-07` became `2026-07-06`). Fixed by parsing each format separately.
- **Price imputation:** missing prices were first filled with the overall median, which gave laptops a keyboard-level price. Fixed by using the median per product.
- `validate.py` re-checks every date against the raw data and confirms each product has a single price.

## Results
- 158 → 150 rows
- 0 missing values remain in the cleaned file (5 unknown dates, 6 missing phones, and 15 missing/invalid emails are labeled with placeholders)
- Output: `Sales_Report_Cleaned.xlsx`

## Tools
Python 3, pandas, NumPy, openpyxl

## How to Run
```bash
pip install pandas numpy openpyxl
python code.py
python validate.py
```
Keep `data_pesanan_kotor.csv` in the same folder as the scripts.

## Project Structure
```
├── LICENSE
├── README.md
├── data_pesanan_kotor.csv
├── code.py
├── validate.py
└── Sales_Report_Cleaned.xlsx
```
## Copyright
Copyright (c) 2026 Ilham Gunawan. All Rights Reserved.
This repository is shared for portofolio showcase purposes only. Copying, modifying, or redistributing any part of this codebase without explicit permission is prohibited.

