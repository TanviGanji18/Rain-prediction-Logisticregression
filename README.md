# Rain Prediction using Logistic Regression

## Project Overview

This project predicts whether it will rain tomorrow using weather information.

The model is developed using Logistic Regression and deployed using Streamlit.

---

## Dataset

Rain in Australia Dataset

Features used:

- MinTemp
- MaxTemp
- Rainfall
- Humidity9am
- Humidity3pm
- Pressure9am
- Pressure3pm
- WindSpeed9am
- WindSpeed3pm
- RainToday

Target:

RainTomorrow

Output:

- Rain expected tomorrow
- No rain tomorrow

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

---

## Workflow

1. Data preprocessing
2. Handle missing values
3. Label encoding
4. Train-test split
5. Scaling
6. Logistic Regression
7. Model evaluation
8. Save model
9. Streamlit deployment

---

## Evaluation Metrics

- Accuracy Score
- Confusion Matrix
- Classification Report

---

## Run Project

pip install -r requirements.txt

streamlit run app.py