# Excel Report Automator

A Python automation tool that generates fake sales data, processes it with Pandas, and produces a formatted Excel report with summary statistics and a revenue chart.

## What It Does

- Generates realistic sales data (200 rows) and saves it as a CSV
- Loads and processes the CSV with Pandas — total revenue, average order value, best selling product, revenue by region and product
- Writes a formatted Excel report with three sheets: Raw Data, Summary, and Chart

## Project Structure

```
excel-report-automator/
├── data/
│   └── sales_data.csv          # generated automatically on run
├── output/
│   └── sales_report.xlsx       # generated automatically on run
├── generate_data.py            # creates fake sales CSV
├── processor.py                # loads and summarizes data with Pandas
├── report.py                   # builds Excel file with openpyxl
├── logger_setup.py             # rotating file + console logging
├── main.py                     # wires everything together
└── requirements.txt
```

## Setup

**1. Clone the repo and install dependencies:**

```bash
git clone https://github.com/rakibul-islam-rifat/excel-report-automator
cd excel-report-automator
uv pip install -r requirements.txt
```

**2. Run the automator:**

```bash
python main.py
```

The `data/` folder and CSV are created automatically on first run.

## Output

The generated `sales_report.xlsx` contains three sheets:

- **Raw Data** — full 200-row sales table
- **Summary** — total revenue, average order value, best selling product, revenue breakdown by region and product
- **Chart** — bar chart of revenue by product

## Dependencies

- `pandas` — data loading and aggregation
- `openpyxl` — Excel file generation and charting
