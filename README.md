# Dockerized Apache Airflow MySQL Export

An Apache Airflow 3.4 project that runs a scheduled DAG, reads city data from MySQL, and exports it to CSV.

## Prerequisites

- Docker Desktop
- A reachable MySQL instance

## Setup

1. Copy `.env.example` to `.env`.
2. Set the MySQL credentials and the Airflow administrator password.
3. Start the stack:

   ```powershell
   docker compose up -d
   ```

4. Open Airflow at `http://localhost:8080`.

The `first` DAG runs every five minutes and writes `logs/hii_1.csv` in the project directory from the Airflow worker.
