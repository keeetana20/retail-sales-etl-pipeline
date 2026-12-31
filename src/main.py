
from extract import extract_data
from transform import transform_data
from load import load_data


def run_pipeline():

    print("================================")
    print(" RETAIL SALES ETL PIPELINE")
    print("================================")

    # Extract
    raw_data = extract_data()

    # Transform
    clean_data = transform_data(raw_data)

    # Load
    load_data(clean_data)

    print("\n================================")
    print(" ETL PIPELINE EXECUTED SUCCESSFULLY")
    print("================================")


if __name__ == "__main__":
    run_pipeline()
