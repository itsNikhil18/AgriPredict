# 🌱 AgriPredict – Smart Crop Recommendation System

An ML-powered crop recommendation system that helps farmers identify suitable crops based on soil nutrients and environmental conditions.

AgriPredict uses Machine Learning to analyse agricultural parameters and recommend the most suitable crop for cultivation.

## 🚀 Live Demo

🚀 **Live Demo:** [Try AgriPredict](https://agripredict-yg2v.onrender.com)

## 📌 Project Overview

Choosing the right crop is an important decision in agriculture. Soil nutrient levels, temperature, humidity, pH and rainfall all influence crop growth and productivity.

**AgriPredict** aims to simplify this decision-making process by analysing these parameters and providing crop recommendations through a simple web application.

Users enter their agricultural data, and the trained Machine Learning model predicts a suitable crop.

## ✨ Features

- 🌾 **Crop Recommendation:** Predicts a suitable crop based on user inputs.
- 🧪 **Soil Nutrient Analysis:** Uses Nitrogen, Phosphorus and Potassium values.
- 🌡️ **Weather Parameters:** Considers temperature, humidity and rainfall.
- ⚗️ **Soil pH Analysis:** Includes soil pH as a prediction parameter.
- 🤖 **Machine Learning:** Uses a trained ML model for crop prediction.
- 🌐 **Web Interface:** Simple and user-friendly Flask application.
- 📊 **Data Processing:** Uses preprocessing and scaling components for model inputs.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application framework |
| Scikit-learn | Machine Learning |
| Pandas | Data handling |
| NumPy | Numerical operations |
| HTML & CSS | Frontend development |
| Pickle | Model and scaler storage |

## 📥 Input Parameters

The system uses seven agricultural parameters:

| Parameter | Description |
|---|---|
| Nitrogen (N) | Nitrogen content in soil |
| Phosphorus (P) | Phosphorus content in soil |
| Potassium (K) | Potassium content in soil |
| Temperature | Environmental temperature in °C |
| Humidity | Humidity percentage |
| pH | Soil pH value |
| Rainfall | Rainfall in millimetres |

## ⚙️ Project Structure

```text
AgriPredict/
│
├── app.py
├── Crop_recommendation.csv
├── crop_recommendation.pkl
├── standardscaler.pkl
├── minmaxscaler.pkl
├── ML_Project.ipynb
├── requirements.txt
├── README.md
│
├── static/
│   └── CSS, images and other static files
│
└── templates/
    └── HTML templates
```

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd AgriPredict
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## 🔄 How It Works

1. The user opens the AgriPredict web application.
2. The user enters soil nutrient values.
3. The user provides temperature, humidity, pH and rainfall details.
4. The application processes the submitted values.
5. The trained Machine Learning model analyses the input.
6. The system displays the recommended crop.

## 🎯 Project Objectives

- Apply Machine Learning to a real-world agricultural problem.
- Demonstrate the use of predictive modelling in agriculture.
- Simplify crop selection using soil and environmental parameters.
- Build an accessible web-based agricultural recommendation tool.

## 🔮 Future Enhancements

- Integration of real-time weather information.
- Soil analysis using uploaded soil reports.
- Multilingual support for Indian farmers.
- Fertilizer recommendation system.
- Regional crop recommendations.
- Integration with additional agricultural datasets.

## ⚠️ Disclaimer

AgriPredict is an educational Machine Learning project. Its recommendations are based on the trained model and provided input parameters. Actual crop selection should also consider local agricultural conditions and expert advice.

## 👨‍💻 Developer

**Nicksss**

MCA Student | AI & Machine Learning Enthusiast | AI Automation & Generative AI

## 📄 License

This project is intended for educational and learning purposes.