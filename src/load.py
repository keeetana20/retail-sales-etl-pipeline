
import os
import pandas as pd

from sqlalchemy import create_engine, URL


def load_data(df):

    # Database configuration
    connection_url = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=os.environ.get("MYSQL_PASSWORD"),
        host="localhost",
        port=3306,
        database="retail_warehouse"
    )

    engine = create_engine(connection_url)

    # Load processed data into MySQL
    df.to_sql(
        name="sales",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("\nLOADING COMPLETED")
    print("Records loaded into MySQL:", len(df))

    engine.dispose()
