# 🌱 Smart Farming & Precision Agriculture

An AI-powered Smart Farming Dashboard built using Python, Machine Learning, and Streamlit to help farmers make better agricultural decisions through crop yield prediction and intelligent farming recommendations.

## 🚀 Live Demo

Experience the Smart Farming Dashboard here:

🌱 **[Launch Smart Farming Application](https://smart-farming-dashboard-yr493qdf9vv6utjffdhuer.streamlit.app/)**
## 📌 Project Overview

Agriculture plays an important role in our economy. Farmers often face challenges in selecting suitable crops, fertilizers, and farming resources based on soil and environmental conditions.

This project aims to address these challenges using Machine Learning. It provides a dashboard where users can enter agricultural parameters and receive predictions and recommendations to support better farming decisions.

## 🎯 Objectives

- Predict crop yield using Machine Learning.
- Help farmers identify suitable crops based on agricultural conditions.
- Provide fertilizer recommendations.
- Support better utilization of farming resources.
- Improve data-driven agricultural decision-making.

## ✨ Key Features

- **Crop Yield Prediction:** Predicts expected crop yield based on input parameters.
- **Crop Recommendations:** Helps identify suitable crops for given conditions.
- **Fertilizer Recommendations:** Provides fertilizer suggestions.
- **Farm Overview:** Displays important agricultural information.
- **Crop Health Analytics:** Helps users explore farming-related data.
- **Yield Prediction Center:** Allows users to enter parameters and generate predictions.
- **Resource Management:** Supports better farming resource planning.
- **Interactive Dashboard:** User-friendly interface developed using Streamlit.

## 🧠 Machine Learning Approach

The project uses a Machine Learning model based on Random Forest Regression for crop yield prediction.

### Why Random Forest Regression?

- Handles multiple input features.
- Can capture complex relationships between agricultural parameters.
- Combines multiple decision trees.
- Suitable for predicting continuous numerical values such as crop yield.

## ⚙️ Data Preprocessing

The agricultural dataset is processed before model training. The preprocessing workflow includes:

- Handling missing values.
- Removing duplicate records.
- Removing unnecessary columns.
- Preparing relevant features for model training.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **Data Processing:** Pandas, NumPy
- **Visualization:** Plotly
- **Dashboard:** Streamlit
- **Development Environment:** Visual Studio Code
- **Model Storage:** Pickle

## 📂 Project Structure

```text
Smart-Farming-Dashboard/
│
├── app.py
├── model.py
├── generate_data.py
├── crop_data.csv
├── SPAS-Dataset-BD.csv
├── yield_model.pkl
├── requirements.txt
└── README.md
```

## 🚀 How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/charankalyan9/smart-farming-dashboard.git
```

2. Navigate to the project folder:

```bash
cd smart-farming-dashboard
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

5. Open the local URL displayed in the terminal.

## 🌍 Expected Impact

The project aims to help farmers make informed decisions about crop selection, fertilizer usage, and expected yield.

By combining Machine Learning with an interactive dashboard, it supports data-driven farming and promotes efficient agricultural resource utilization.

## 🔮 Future Enhancements

- Integration with real-time weather APIs.
- Soil sensor and IoT integration.
- More advanced crop disease detection.
- Region-specific agricultural recommendations.
- Multilingual support for farmers.

## 👨‍💻 Developer

**Charan Kalyan**

GitHub: https://github.com/charankalyan9

---

*Smart Farming – Using Machine Learning to support smarter agricultural decisions.*
