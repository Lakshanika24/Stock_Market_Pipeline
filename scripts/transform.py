import pandas as pd

def transform_data():
    df = pd.read_csv("/opt/airflow/data/stock_data.csv")

    # calculate price change
    df["price_change"] = df["price"].diff()
    df["price_change"] = df["price_change"].fillna(0)

    df.to_csv("/opt/airflow/data/stock_transformed.csv", index=False)

    print("Transform completed")