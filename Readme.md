# Monthly Sales Report Tool

A command-line tool that turns a folder of messy daily sales CSV files into one clean file and a monthly report.

## The problem

A shop exports one CSV per day (`sales_2026-10-01.csv`, `sales_2026-10-02.csv`, ...). The files are edited by hand, so product names have inconsistent capitals and spaces, some quantities and prices are blank, negative or text, some rows are empty, and phone numbers come in different formats. This tool cleans all of that and totals the month.

## What it does

- Reads every file named `sales_*.csv` in the folder you give it, and ignores other files such as `notes.txt`
- Cleans product names (trims spaces, consistent capitalization, so `  tea` and `TEA` become `Tea`)
- Cleans phone numbers to 10 digits (a missing phone is left blank)
- Skips and counts bad rows instead of crashing
- Adds a `date` column taken from each file name
- Writes a JSON report and a combined clean CSV

## Requirements

Python 3.10 or newer. There are no external packages, because it only uses the standard library.
Check with:
```bash
python --version
```

If it isn't installed, download it from [python.org](https://www.python.org/downloads/).

## How to run

```bash
git clone <https://github.com/sud0-kami/beginner_python-_projects.git>
cd monthly_report
python3 -m venv .venv
source .venv/bin/activate
python main_content/data_manager.py sales_data
```

Replace `sales_data` with the folder that holds your sales files.

## Example output

```
Files read: 4
Rows read: 50
Rows written: 38
Empty rows skipped: 2
Total revenue: 4997.0
Total units: 92
incorrect quantity: 3
the price is negative: 1
incorrect price: 4
the quantity is zero: 1
the quantity is negative: 1
```

Rows read always equals rows written plus rows skipped.

## Output files

Both files are written to the `report/` folder:
- `report.json`: total revenue, total units, and revenue per product sorted from highest to lowest
- `clean_sales.csv`: every valid sale from all days combined, with the columns `date, product, quantity, price, customer_phone`

## Rows that are skipped

A row is skipped, and counted in the summary, when:

- it is completely empty
- the quantity is blank, not a whole number, or not above 0
- the price is blank, not a number, or not above 0

## Error handling

- A folder that doesn't exist prints `Folder not found` and stops
- A folder with no `sales_*.csv` files prints `No files found`
