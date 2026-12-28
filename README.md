# Diabetes Prediction System

A supervised Machine Learning project that predicts the possibility of diabetes using patient health information. The project includes model training, a FastAPI prediction API, a Gradio user interface, and Docker-based containerization.

## Project Overview

This project uses a labelled diabetes dataset to train and evaluate Machine Learning classification models. The trained model is saved and used by a FastAPI backend to generate predictions. A Gradio interface allows users to enter patient information and receive predictions through the API.

### Main Features

- Supervised Machine Learning for diabetes prediction.
- Model training and evaluation using the dataset.
- Saved trained model for reuse during prediction.
- FastAPI backend with prediction and health-check endpoints.
- Gradio frontend for user interaction.
- Docker containers for the backend and frontend.
- Docker Compose to run both services together.
- Git and GitHub for source-code version control.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset loading and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning model training and evaluation |
| Joblib | Saving and loading the trained model |
| FastAPI | Backend REST API |
| Uvicorn | Running the FastAPI application |
| Gradio | User interface |
| Docker | Containerization |
| Docker Compose | Running multiple containers |
| Git and GitHub | Version control and project hosting |

## Project Structure

```text
classroom/
│
├── diabetes_prediction_dataset.csv
├── train.py
├── main.py
├── demo.py
│
├── diabetes_model.joblib
├── model_comparison.csv
├── model_metadata.json
│
├── requirements.txt
├── Dockerfile
├── Dockerfile.demo
├── compose.yaml
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

### File Description

| File | Description |
|---|---|
| `diabetes_prediction_dataset.csv` | Dataset used for supervised model training |
| `train.py` | Loads the dataset, trains and evaluates Machine Learning models, and saves the trained model and related results |
| `main.py` | FastAPI backend that loads the trained model and provides prediction endpoints |
| `demo.py` | Gradio frontend through which users enter information and request predictions |
| `diabetes_model.joblib` | Saved trained Machine Learning model |
| `model_comparison.csv` | Stores model-comparison results produced during training |
| `model_metadata.json` | Stores model-related metadata |
| `requirements.txt` | Python dependencies required by the project |
| `Dockerfile` | Instructions for building the FastAPI backend image |
| `Dockerfile.demo` | Instructions for building the Gradio frontend image |
| `compose.yaml` | Configuration for running the API and UI containers together |
| `.dockerignore` | Excludes unnecessary files from Docker build contexts |
| `.gitignore` | Prevents selected unnecessary or sensitive files from being committed |
| `.env.example` | Example environment-variable configuration |

## Machine Learning Workflow

The project follows a supervised Machine Learning workflow:

1. **Dataset loading:** The diabetes dataset is loaded from the CSV file.
2. **Data preparation:** The dataset is prepared for model training.
3. **Feature and target separation:** Input features are separated from the target column.
4. **Train-test split:** The data is divided into training and testing sets.
5. **Model training:** Classification models are trained using the training data.
6. **Model evaluation:** Models are evaluated using the testing data.
7. **Model comparison:** The comparison results are saved in `model_comparison.csv`.
8. **Model saving:** The selected trained model is saved as `diabetes_model.joblib`.
9. **Prediction:** The saved model is loaded by the FastAPI application to predict new input data.

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/thekinginthenorth2511-commits/diabetes-prediction.git
cd diabetes-prediction
```

### 2. Create a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Train the Machine Learning model

```bash
python train.py
```

This runs the training script and generates the model-related output files.

### 5. Start the FastAPI backend

```bash
python -m uvicorn main:app --reload
```

The API will normally be available at:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Health-check endpoint:

```text
http://127.0.0.1:8000/health
```

Prediction endpoint:

```text
POST http://127.0.0.1:8000/predict
```

Use the request schema displayed in the `/docs` page to test predictions.

### 6. Start the Gradio frontend

Open another terminal, activate the virtual environment, and run:

```powershell
python demo.py
```

The Gradio interface is normally available at:

```text
http://127.0.0.1:7860
```

The frontend sends the entered patient information to the FastAPI `/predict` endpoint and displays the prediction returned by the backend.

## Running with Docker

Docker is used to package the backend and frontend into separate containers.

### 1. Build and start the containers

From the project directory, run:

```bash
docker compose up -d --build
```

### 2. Check running containers

```bash
docker compose ps
```

### 3. Open the applications

| Service | Local URL |
|---|---|
| FastAPI backend | http://localhost:8001 |
| FastAPI documentation | http://localhost:8001/docs |
| Gradio frontend | http://localhost:7860 |

The API container uses port `8000` internally and is mapped to host port `8001`. The Gradio container uses port `7860`.

The Gradio container communicates with the API container using the Docker Compose service address:

```text
http://api:8000
```

### 4. View container logs

```bash
docker compose logs
```

To view only the API logs:

```bash
docker compose logs api
```

To view only the frontend logs:

```bash
docker compose logs ui
```

### 5. Stop the containers

```bash
docker compose down
```

To rebuild the frontend after changing `demo.py`:

```bash
docker compose up -d --build ui
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Checks whether the API is running |
| POST | `/predict` | Accepts patient information and returns a diabetes prediction |

You can test these endpoints using the FastAPI Swagger documentation at `/docs`.

## Docker Architecture

The project uses two separate Docker services:

- **API service:** Builds from `Dockerfile` and runs the FastAPI application.
- **UI service:** Builds from `Dockerfile.demo` and runs the Gradio interface.

Docker Compose connects the two services through an internal network. The frontend sends prediction requests to the backend using the service name `api`.

## Git and GitHub

The project is maintained using Git and hosted on GitHub.

**GitHub repository:**

https://github.com/thekinginthenorth2511-commits/diabetes-prediction

Useful Git commands:

```bash
git status
git add .
git commit -m "Update project documentation"
git push origin main
```

## Future Improvements

- Deploy the FastAPI backend and Gradio frontend to a cloud hosting platform.
- Add more model evaluation and performance visualizations.
- Improve input validation and error handling.
- Add automated tests for the API and prediction pipeline.
- Improve the frontend design and prediction-result presentation.

## Disclaimer

This project is developed for educational and demonstration purposes. Its predictions are not a medical diagnosis and should not be used as a substitute for professional medical advice.