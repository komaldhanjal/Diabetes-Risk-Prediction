# Diabetes Prediction System 

🩺 Diabetes Prediction System using Machine Learning
📌 Project Overview

The Diabetes Prediction System is a Machine Learning project that predicts the risk of diabetes based on patient health parameters. The project uses multiple machine learning models and provides an interactive Streamlit web interface where users can enter health details and receive predictions.

The system also stores prediction results in a MySQL database for future analysis.

This project demonstrates the use of data preprocessing, machine learning models, visualization, and deployment using Streamlit.

🚀 Features

Predicts diabetes risk using machine learning models

Interactive Streamlit Web UI

Two model options:

ANN Model (Artificial Neural Network)

Regression Model

Stores prediction results in MySQL database

Data visualization using Matplotlib

Patient health parameter input form

Displays prediction confidence and risk level

Option to view saved prediction data

🛠️ Technologies Used
Programming Language

Python

Libraries

NumPy

Pandas

Matplotlib

Scikit-learn

Streamlit

Pickle

Database

MySQL

Tools

Jupyter Notebook

Streamlit

📊 Dataset

The project uses a Diabetes dataset containing medical attributes such as:

Age

Hypertension

Heart Disease

Smoking History

BMI

HbA1c Level

Blood Glucose Level

These features are used by the machine learning models to predict whether a patient has a high risk of diabetes.

🧠 Machine Learning Models

The project includes two prediction models:

1️⃣ ANN Model

Artificial Neural Network used for classification of diabetes risk.

2️⃣ Regression Model

Regression-based model used to estimate probability of diabetes.

📂 Project Structure
Diabetes-Prediction-System
│
├── class.ipynb          # ANN model training notebook
├── reg.ipynb            # Regression model notebook
├── Graph.ipynb          # Data visualization notebook
├── ui.py                # Streamlit user interface
├── class.pkl            # Trained ANN model
├── Reg.pkl              # Trained regression model
├── diabetes_dataset.csv # Dataset
└── README.md
💻 Streamlit User Interface

The project includes a modern Streamlit UI where users can:

Enter patient health data

Select prediction model

Get diabetes risk prediction

View prediction confidence

Save results in database

View saved predictions
