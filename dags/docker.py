import pandas as pd
import os
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
import pymysql
from datetime import datetime


def mysql():
    my={
        'host': os.getenv("MYSQL_HOST", "host.docker.internal"),
        'user': os.environ["MYSQL_USER"],
        'password': os.environ["MYSQL_PASSWORD"],
        'database': os.environ["MYSQL_DATABASE"],
        'port': int(os.getenv("MYSQL_PORT", "3306"))
    }
    
    connection=pymysql.connect(**my)
    try:
        query = "SELECT * FROM city;"

        df = pd.read_sql(query, connection)

        print(df.head())
        print("Total records:", len(df))
        hii=1
       
    
        df.to_csv(f'/opt/airflow/logs/hii_{hii}.csv', index=False)
        hii=hii+1
        print("CSV file created successfully!")

    finally:
        connection.close()

with DAG(
    dag_id="first",
    start_date=datetime(2026,12,3),
    schedule="*/5 * * * *",
    catchup=False
)as dag:
    
    t1=PythonOperator(
        task_id="mysql",
        python_callable=mysql
    )
