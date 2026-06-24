import pandas as pd

def extract_stock_data():
    data = {
        "date": ["2026-01-01", "2026-01-02", "2026-01-03"],
        "stock": ["AAPL", "AAPL", "AAPL"],
        "price": [180, 185, 190]
    }

    df = pd.DataFrame(data)
    df.to_csv("/opt/airflow/data/stock_data.csv", index=False)

    print("Extract completed")