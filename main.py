from pathlib import Path

from generate_data import generate_data, save_to_csv
from logger_setup import setup_logging
from processor import process_data
from report import generate_report

setup_logging("excel.log")


def main(num: int) -> None:
    data = generate_data(num)
    save_to_csv(data)

    processed_data: dict = process_data(
        Path(__file__).parent / "data" / "sales_data.csv"
    )
    generate_report(processed_data)


if __name__ == "__main__":
    main(200)
