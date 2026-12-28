<<<<<<< HEAD
# Diabetes Prediction Project

This project trains supervised machine-learning classifiers using the supplied
`diabetes_prediction_dataset.csv`, exposes predictions through FastAPI, and
provides a Gradio user interface.

## Dataset columns

- `gender`
- `age`
- `hypertension`
- `heart_disease`
- `smoking_history`
- `bmi`
- `HbA1c_level`
- `blood_glucose_level`
- `diabetes` — target column (`0` = No diabetes, `1` = Diabetes)

The training script compares Logistic Regression, Decision Tree, Random Forest,
and Gradient Boosting using a stratified 80:20 train/test split. It selects the
model with the highest test ROC-AUC and saves the trained pipeline.

## 1. Open the project

Extract the ZIP file and open the `Diabetes_Prediction_Project` folder in VS Code.
Make sure the CSV file is in the same folder as `train.py`.

## 2. Create and activate a virtual environment

PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 3. Install packages

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Train and compare models

```powershell
python train.py
```

This creates:
- `diabetes_model.joblib`
- `model_comparison.csv`
- `model_metadata.json`

## 5. Start the FastAPI backend

Keep the virtual environment activated:

```powershell
python -m uvicorn main:app --reload
```

Open the API documentation at http://127.0.0.1:8000/docs

## 6. Start the Gradio frontend

Open a **second VS Code terminal**, activate the same environment, and run:

```powershell
.venv\Scripts\Activate.ps1
python demo.py
```

Open the local Gradio URL printed in the terminal.

## API example

POST `http://127.0.0.1:8000/predict`

```json
{
  "gender": "Female",
  "age": 45,
  "hypertension": 0,
  "heart_disease": 0,
  "smoking_history": "never",
  "bmi": 27.5,
  "HbA1c_level": 5.7,
  "blood_glucose_level": 120
}
```

## Important

This project is for learning and software demonstration only. The dataset and
model can contain bias and errors. Predictions are not medical advice, a
diagnosis, or a substitute for a qualified healthcare professional.
=======
# diabetes-prediction
>>>>>>> b9d56e2ef52f333a4f5361011c9588fea8ddc8b3
