
# Diabetes Prediction Using Artificial Neural Networks

## Project Overview
This project focuses on predicting diabetes using Artificial Neural Networks (ANN) and machine learning techniques. It includes model development, prediction, and a Streamlit web application for user interaction.

## Technologies Used
- Python
- TensorFlow / Keras
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Joblib
- Jupyter Notebook

## Project Structure
- `app.py` – Streamlit application for diabetes prediction.
- `diabetes.csv` – Dataset used for model development.
- `DiabetesModel&Streamlit.ipynb` – ANN model development and Streamlit model preparation.
- `DiabetesPredictiveModel.ipynb` – Separate ANN predictive model implementation.
- `diabetes_model.h5` – Model weights used by the Streamlit application.
- `pima_diabetes_model.h5` – Saved model used in the predictive model notebook.
- `scaler.pkl` – Saved feature scaler used by the Streamlit application.
- `requirements.txt` – Project dependencies.

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/joyndash/diabetes-prediction.git
   ```

2. Navigate to the project directory:

   ```bash
   cd diabetes-prediction
   ```

3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Run the following command:

```bash
streamlit run app.py
```

The application will open in your web browser.

## Prediction Features

The Streamlit application accepts the following input features:

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

## Disclaimer

This project is developed for educational and demonstration purposes. Its predictions should not be used as a substitute for professional medical diagnosis or advice.

