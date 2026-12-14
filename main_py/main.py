import csv
import re
import json
import argparse
import sys
from pathlib import Path

def clean_row(row):
    product = (row["product"]or "").strip().title()
    quantity = (row["quantity"] or "").strip()
    try:
        quantity = int(quantity)
        if quantity < 0:
            return "the quantity is negative"
        elif quantity == 0:
            return "the quantity is zero"
    except ValueError:
        return "incorrect quantity"
    price = (row["price"] or "").strip()
    try:
        price = float(price)
        if price < 0:
            return "the price is negative"
        elif price == 0.0:
            return "the price is zero"
    except ValueError:
        return "incorrect price"
    customer_phone = re.sub(r"\D", "", row["customer_phone"] or "")[-10:]
    return {"product":product,"quantity":quantity,"price":price,"customer_phone":customer_phone}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder")
    args = parser.parse_args()
    folder = Path(args.folder)
    files = []
    rows_read = 0
    empty_skipped = 0
    skipped = {}
    rows_written = 0
    cleaned = []
    total_revenue = 0
    total_units = 0
    revenue_by_product = {}
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        sys.exit(1)
    else:
        files = sorted(folder.glob("sales_*.csv"))
        if not files:
            print(f"No files found: {folder}")
            sys.exit(1)
    for file in files:
        date = file.stem.replace("sales_", "")
        with open(file,newline = "",encoding="utf-8")as f:
            for row in csv.DictReader(f):
                rows_read += 1
                if not any((v or "").strip() for v in row.values()):
                    empty_skipped += 1
                    continue
                clean = clean_row(row)
                if isinstance(clean, str):
                    skipped[clean] = skipped.get(clean, 0) + 1
                    continue
                rows_written += 1
                clean["date"] = date
                cleaned.append(clean)
    for row in cleaned:
        total_revenue += row["quantity"]*row["price"]
        total_units += row["quantity"]
        revenue_by_product[row["product"]] = revenue_by_product.get(row["product"], 0) + row["quantity"]*row["price"]

    revenue_by_product = dict(sorted(revenue_by_product.items(), key=lambda pair: pair[1], reverse=True))
    report = {"total_revenue": total_revenue, "total_units": total_units, "revenue_by_product": revenue_by_product}
    Path("report").mkdir(exist_ok=True)
    with open("report/report.json","w",encoding="utf-8") as f:
        json.dump(report,f,indent=2)
    with open("report/clean_sales.csv","w",newline = "",encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "product", "quantity", "price", "customer_phone"])
        writer.writeheader()
        writer.writerows(cleaned)
    print(f"Files read: {len(files)}")
    print(f"Rows read: {rows_read}")
    print(f"Rows written: {rows_written}")
    print(f"Empty rows skipped: {empty_skipped}")
    print(f"Total revenue: {total_revenue}")
    print(f"Total units: {total_units}")
    print(f"Revenue by product: {revenue_by_product}")
    for key, value in skipped.items():
        print(f"{key}: {value}")
if __name__ == "__main__":
    main()