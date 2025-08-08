# Dockerized Stock Market Data Pipeline

A containerized data pipeline that fetches stock market data from an API, processes it, and stores it in PostgreSQL using Airflow/Dagster for orchestration.

## Features
- Scheduled data fetching from stock market API (Alpha Vantage/Yahoo Finance)
- Data processing and storage in PostgreSQL
- Robust error handling and data validation
- Dockerized environment for easy deployment
- Secure credential management using environment variables

## Prerequisites
- Docker (v20.10+)
- Docker Compose (v1.29+)
- API key from Alpha Vantage (https://www.alphavantage.co/) or Yahoo Finance

## Setup
1. Clone this repository:
`git clone https://github.com/yourusername/stock-data-pipeline.git`
`cd stock-data-pipeline`

2. Create a .env file in the project root with these contents:
`# Database configuration
POSTGRES_USER=stockuser
POSTGRES_PASSWORD=stockpass
POSTGRES_DB=stockdb
# API configuration
API_KEY=your_api_key_here
API_BASE_URL=https://www.alphavantage.co/query
STOCK_SYMBOLS=AAPL,MSFT,GOOGL
# Orchestrator configuration
AIRFLOW_UID=1000  # For Airflow only`

## Running the Pipeline
1. Start the services:
`docker-compose up -d --build`

2. For Airflow:
- Access the UI at http://localhost:8080
- Default credentials: airflow/airflow

3. The pipeline will automatically:
- Fetch data hourly/daily (as configured)
- Process and store in PostgreSQL
- Handle errors gracefully

## Database Access
- Host: postgres
- Port: 5432
- Database: stockdb
- User: stockuser
- Password: stockpass

## Customization
- Modify STOCK_SYMBOLS in .env to change tracked stocks
- Adjust schedule in the DAG/job file
- Change data processing logic in fetch_stock_data.py

## Troubleshooting
- Check logs: `docker-compose logs`
- Reset containers: `docker-compose down -v`
- Ensure API key is valid
- Verify database connection settings

## Project Structure
- docker-compose.yml - Container orchestration
- airflow/dags/stock_dag.py - Airflow DAG (or Dagster job)
- scripts/fetch_and_update.py - Data fetching/processing logic
