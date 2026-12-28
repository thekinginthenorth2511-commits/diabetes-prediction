
import os
import requests
import gradio as gr

# Docker uses http://api:8000
# Running locally uses http://127.0.0.1:8000
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")


def predict_diabetes(
    gender,
    age,
    hypertension,
    heart_disease,
    smoking_history,
    bmi,
    hba1c,
    glucose
):
    payload = {
        "gender": gender,
        "age": age,
        "hypertension": int(hypertension),
        "heart_disease": int(heart_disease),
        "smoking_history": smoking_history,
        "bmi": bmi,
        "HbA1c_level": hba1c,
        "blood_glucose_level": glucose
    }

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json=payload,
            timeout=30
        )

        if not response.ok:
            return f"API error ({response.status_code}): {response.text}"

        result = response.json()

        return (
            f"**Model result:** {result['result']}  \n"
            f"**Estimated probability:** "
            f"{result['diabetes_probability'] * 100:.2f}%  \n"
            f"**Model category:** {result['risk_level']}  \n\n"
            f"_{result.get('note', 'Educational model output only.')}_"
        )

    except requests.exceptions.ConnectionError:
        return (
            "Cannot connect to FastAPI. "
            "Check whether the backend container is running."
        )

    except requests.exceptions.RequestException as exc:
        return f"Request failed: {exc}"


with gr.Blocks(title="Diabetes Prediction") as demo:

    gr.Markdown("# Diabetes Prediction")

    gr.Markdown(
        "Enter the details below to get a machine-learning model estimate. "
        "**This tool is for educational demonstration only, "
        "not medical diagnosis.**"
    )

    with gr.Row():
        gender = gr.Dropdown(
            ["Female", "Male", "Other"],
            value="Female",
            label="Gender"
        )

        age = gr.Number(
            value=45,
            label="Age",
            minimum=0,
            maximum=120
        )

        bmi = gr.Number(
            value=27.5,
            label="BMI",
            minimum=0,
            maximum=100
        )

    with gr.Row():
        hypertension = gr.Radio(
            choices=[("No", 0), ("Yes", 1)],
            value=0,
            label="Hypertension"
        )

        heart_disease = gr.Radio(
            choices=[("No", 0), ("Yes", 1)],
            value=0,
            label="Heart disease"
        )

        smoking_history = gr.Dropdown(
            ["never", "No Info", "current", "former", "ever", "not current"],
            value="never",
            label="Smoking history"
        )

    with gr.Row():
        hba1c = gr.Number(
            value=5.7,
            label="HbA1c level",
            minimum=0,
            maximum=20
        )

        glucose = gr.Number(
            value=120,
            label="Blood glucose level",
            minimum=0,
            maximum=1000
        )

    submit = gr.Button("Predict", variant="primary")
    output = gr.Markdown()

    submit.click(
        predict_diabetes,
        inputs=[
            gender,
            age,
            hypertension,
            heart_disease,
            smoking_history,
            bmi,
            hba1c,
            glucose
        ],
        outputs=output
    )


if __name__ == "__main__":
    demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.getenv("PORT", "7860"))
)

