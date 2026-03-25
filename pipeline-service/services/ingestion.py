import requests
import dlt
from dlt.destinations import postgres
import os

FLASK_API_URL = os.getenv("FLASK_API_URL", "http://mock-server:5000/api/customers")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@postgres:5432/customer_db")

def fetch_flask_data():
    page = 1
    limit = 10
    all_data = []
    
    while True:
        response = requests.get(f"{FLASK_API_URL}?page={page}&limit={limit}")
        if response.status_code != 200:
            break
            
        data = response.json()
        customers = data.get("data", [])
        
        if not customers:
            break
            
        all_data.extend(customers)
        
        if len(all_data) >= data.get("total", 0):
            break
            
        page += 1
        
    return all_data

def run_ingestion():
    # Fetch data
    customers_data = fetch_flask_data()
    
    if not customers_data:
        return 0
        
    # Configure dlt pipeline
    pipeline = dlt.pipeline(
        pipeline_name="customer_ingestion",
        destination="postgres",
        dataset_name="public" 
    )
    
    # Run pipeline with credentials from env or direct. 
    # Use DATABASE_URL as credentials for the postgres destination
    try:
        info = pipeline.run(
            customers_data,
            table_name="customers",
            write_disposition="merge",
            primary_key="customer_id",
            credentials=DATABASE_URL
        )
        return len(customers_data)
    except Exception as e:
        print(f"DLT Error: {e}")
        raise e
