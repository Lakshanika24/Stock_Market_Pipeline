# 📊 Stock Market ETL Pipeline using Apache Airflow

## 📌 Project Overview
This project is a simple **ETL (Extract, Transform, Load) pipeline** built using **Apache Airflow**.  
It processes stock market data in an automated workflow and stores the cleaned output.

---

## 🎯 Objective
To automate stock data processing by:
- Extracting stock price data
- Transforming and cleaning the data
- Loading final processed output

---

## 🛠️ Tech Stack
- Python 🐍
- Apache Airflow 🌬️
- Pandas 📊
- Docker 🐳
- Git & GitHub

---

## ⚙️ Pipeline Workflow

The workflow follows 3 steps:

1. **Extract**
   - Collect stock market data (CSV/API)

2. **Transform**
   - Clean data
   - Calculate price changes

3. **Load**
   - Save final processed dataset

---

## 📁 Project Structure


Stock_Market_Pipeline/
│
├── dags/
│ └── stock_pipeline_dag.py # Airflow DAG
│
├── scripts/
│ ├── extract.py # Extract logic
│ ├── transform.py # Transform logic
│ └── load.py # Load logic
│
├── data/
│ └── stock_data.csv
│
├── docker-compose.yml
├── requirements.txt
└── README.md


---

## 🚀 How to Run

### Step 1: Start Airflow
```bash
docker-compose up -d
Step 2: Open Airflow UI
http://localhost:8080
Step 3: Enable DAG
DAG name: stock_market_pipeline
Turn ON DAG
Click Trigger DAG
📊 Example Output
Date	Stock	Price	Price Change
2026-01-01	AAPL	180	0
2026-01-02	AAPL	185	5
🎯 Features

✔ Automated ETL pipeline
✔ Airflow workflow scheduling
✔ Modular Python scripts
✔ Docker-based setup

👩‍💻 Author

Lakshanika T
