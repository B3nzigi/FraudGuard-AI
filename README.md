# FraudGuardAI

FraudGuardAI is a web application for monitoring e-commerce transactions and identifying potentially fraudulent activity. It scores incoming checkout transactions using a trained machine-learning model and behavioral risk signals, stores transactions and alerts in PostgreSQL, and provides a dashboard for reviewing activity. The dashboard also presents a recent-activity risk exposure projection.

## Features

- User registration and login with token-based authentication.
- Checkout risk scoring using an XGBoost model and transaction context such as spending patterns, transaction velocity, and shared IP addresses.
- Fraud alerts with severity levels, review status, and transaction context.
- Live alert updates over WebSockets.
- Dashboard charts for transaction and fraud activity, plus a risk exposure projection based on recent database activity.
- PDF export for forecast metrics.

## Technology

- **Frontend:** React, JavaScript, Vite, Recharts
- **Backend API:** Python, FastAPI
- **ML inference service:** Python, FastAPI, scikit-learn, XGBoost, pandas
- **Database:** PostgreSQL
- **Containers:** Docker Compose

## Run with Docker Compose

### Prerequisites

- Docker Desktop (or Docker Engine) with the Compose plugin
- Git

### Start the application

1. Clone the repository and enter its directory:

   ```bash
   git clone <repository-url>
   cd FraugGuardAI
   ```

2. Create a local `.env` file from the example:

   ```bash
   cp .env.example .env
   ```

   Set `SECRET_KEY` in `.env` to a long, random value before starting the app.

3. Build and start the services:

   ```bash
   docker compose up --build
   ```

4. Open the frontend at [http://localhost:5173](http://localhost:5173). The API is available at [http://localhost:8080](http://localhost:8080), with interactive API documentation at [http://localhost:8080/docs](http://localhost:8080/docs).

Use the registration page to create an account, then sign in to the dashboard. PostgreSQL data is stored in the `postgres_data` Docker volume.

To stop the services, run:

```bash
docker compose down
```

To stop the services and remove the local database volume as well, run `docker compose down -v`.

## Services and ports

| Service | Port | Purpose |
| --- | ---: | --- |
| Frontend | 5173 | React dashboard |
| Backend API | 8080 | Authentication, checkout, dashboard data, and alerts |
| ML service | 8001 | Transaction risk prediction |
| PostgreSQL | 5432 | Application and transaction data |

## Project structure

```text
backend/             FastAPI application and API dependencies
db/                  PostgreSQL schema, migrations, and seed script
frontend/frontend/   React and Vite application
ml_service/          Fraud model inference API, training scripts, and model artifact
docker-compose.yml   Local multi-service setup
```

## Notes

- The ML service loads the model from `ml_service/models/fraud_model.pkl`, which is included in the repository. If you retrain the model, use the scripts in `ml_service/` and keep the generated artifact at that path.
- The forecasting view uses recent transaction activity from the application database to build a baseline projection; it is separate from the XGBoost fraud scoring model.
- The Compose configuration uses simple local development database credentials. Change them and review the service configuration before deploying this project to a shared or production environment.

## License

No license file is currently included. Add a license before redistributing the project if you want to specify reuse terms.
