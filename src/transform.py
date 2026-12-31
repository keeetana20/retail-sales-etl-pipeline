
import pandas as pd

def transform_data(df):

    print("\nTRANSFORMATION STARTED")

    # Remove duplicate orders
    df = df.drop_duplicates(subset=["order_id"])

    # Convert date column
    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    # Convert numeric columns
    numeric_columns = [
        "quantity", "unit_price", "unit_cost"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove records with missing essential values
    required_columns = [
        "order_id", "order_date", "customer_id",
        "product", "category", "quantity",
        "unit_price", "unit_cost", "region"
    ]

    df = df.dropna(subset=required_columns)

    # Remove invalid transactions
    df = df[
        (df["quantity"] > 0) &
        (df["unit_price"] >= 0) &
        (df["unit_cost"] >= 0)
    ].copy()

    # Calculate sales, cost and profit
    df["total_sales"] = (
        df["quantity"] * df["unit_price"]
    )

    df["total_cost"] = (
        df["quantity"] * df["unit_cost"]
    )

    df["profit"] = (
        df["total_sales"] - df["total_cost"]
    )

    # Extract month for analysis
    df["month"] = df["order_date"].dt.month

    # Save cleaned data
    df.to_csv(
        "output/cleaned_sales.csv",
        index=False
    )

    print("TRANSFORMATION COMPLETED")
    print("Clean records:", len(df))

    return df
