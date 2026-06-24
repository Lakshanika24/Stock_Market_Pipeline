import pandas as pd

def load_data():
    df = pd.read_csv("/opt/airflow/data/stock_transformed.csv")

    df.to_csv("/opt/airflow/data/final_stock_data.csv", index=False)

    print("Load completed")