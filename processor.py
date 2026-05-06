import pandas as pd


def process_data(filepath):
    df = pd.read_csv(filepath)

    return {
        "raw": df,
        "total_revenue": df["Total_Price"].sum(),
        "avg_order_value": df["Total_Price"].mean(),
        "best_selling_product": df.groupby("Product_name")["Total_Price"]
        .sum()
        .idxmax(),
        "revenue_by_region": df.groupby("Region")["Total_Price"].sum(),
        "revenue_by_product": df.groupby("Product_name")["Total_Price"].sum(),
    }
