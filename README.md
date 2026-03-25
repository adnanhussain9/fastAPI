# Data Pipeline Ingestion Assessment

This project implements a data pipeline with three Docker services: a Flask mock server, a FastAPI pipeline service, and a PostgreSQL database.

## System Architecture

1.  **Flask Mock Server (Port 5000)**: Serves customer data from a JSON file with pagination support.
2.  **FastAPI Pipeline Service (Port 8000)**: Ingests data from the Flask server into PostgreSQL using the `dlt` library. It also provides endpoints to query the ingested data.
3.  **PostgreSQL (Port 5432)**: Stores customer records with upsert capabilities (merge).

## Prerequisites

-   Docker Desktop (running)
-   git
-   Python 3.10+ (for local generation/testing)

## Project Structure

```text
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── database.py
    ├── Dockerfile
    └── requirements.txt
```

## Setup and Running

1.  **Generate Initial Mock Data** (optional, as it's already included):
    ```bash
    python generate_data.py
    ```

2.  **Build and Start Services**:
    ```bash
    docker-compose up -d --build
    ```

## API Endpoints

### Flask Mock Server (Port 5000)
-   `GET /api/health`: Health check.
-   `GET /api/customers?page=1&limit=10`: Paginated customers list.
-   `GET /api/customers/{customer_id}`: Fetch single customer details.

### FastAPI Pipeline Service (Port 8000)
-   `POST /api/ingest`: Trigger the ingestion process from the Flask mock server to PostgreSQL.
-   `GET /api/customers?page=1&limit=10`: Paginated customers list from database.
-   `GET /api/customers/{customer_id}`: Fetch single customer from database.

## Testing the Flow

1.  **Verify Flask Mock Server**:
    ```bash
    curl "http://localhost:5000/api/customers?page=1&limit=5"
    ```

2.  **Run Ingestion**:
    ```bash
    curl -X POST "http://localhost:8000/api/ingest"
    ```

3.  **Check Ingested Data**:
    ```bash
    curl "http://localhost:8000/api/customers?page=1&limit=5"
    ```

## Technologies Used

-   **Backend Frameworks**: Flask, FastAPI
-   **Database ORM**: SQLAlchemy
-   **Data Ingestion**: [dlt (Data Load Tool)](https://dlthub.com/)
-   **Containerization**: Docker, Docker Compose
-   **Programming Language**: Python 3.10
