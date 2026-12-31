
import pandas as pd
import os

def extract_data():

    file_path = "data/raw_sales.csv"

    if not os.path.exists(file_path):
        raise FileNotFoundError("Raw sales dataset not found!")

    df = pd.read_csv(file_path)

    print("EXTRACTION COMPLETED")
    print("Total records extracted:", len(df))

    return df
