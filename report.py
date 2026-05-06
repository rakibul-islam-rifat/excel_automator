import logging
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference

logger: logging.Logger = logging.getLogger(__name__)
output_path: Path = Path(__file__).parent / "output"
output_path.mkdir(exist_ok=True, parents=True)


def generate_report(data: dict, filepath=output_path / "report.xlsx") -> None:
    wb = Workbook()

    ws1 = wb.active
    ws1.title = "Raw Data"  # type: ignore

    ws2 = wb.create_sheet("Summary")
    ws3 = wb.create_sheet("Chart")

    ws1.append(list(data["raw"].columns))  # type: ignore

    for row in data["raw"].itertuples(index=False):
        ws1.append(list(row))  # type: ignore

    for key, value in data.items():
        if key == "raw":
            continue

        if key in ("revenue_by_product", "revenue_by_region"):
            ws2.append([key])

            for label, amount in value.items():
                current_row = ws2.max_row + 1
                ws2.cell(row=current_row, column=2).value = label
                ws2.cell(row=current_row, column=3).value = amount

        else:
            ws2.append([key, value])

    ws3.append(["Product", "Revenue"])
    for label, amount in data["revenue_by_product"].items():
        ws3.append([label, amount])

    data_ref = Reference(ws3, min_col=2, min_row=1, max_row=ws3.max_row)
    cats_ref = Reference(ws3, min_col=1, min_row=2, max_row=ws3.max_row)

    chart = BarChart()
    chart.type = "col"
    chart.title = "Revenue by Product"
    chart.y_axis.title = "Revenue"
    chart.x_axis.title = "Product"

    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)

    chart.width = 20
    chart.height = 15

    ws3.add_chart(chart, "E5")
    wb.save(filepath)
    logger.info("Report saved to %s", filepath.name)
