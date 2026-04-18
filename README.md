# 🌧️ Rainfall Prediction Project

## 📌 Overview
This project predicts whether rainfall will occur based on weather features using a trained Machine Learning model.

It includes:
- Model training (Jupyter Notebook)
- Saved trained model (.pkl)
- Deployment using Streamlit web app

---

## 📂 Project Files (Flat Structure)
All files are kept in the root directory:

- Rainfall_predicition_final.ipynb  → Model training notebook  
- Rainfall_prediction_deployment.py → Streamlit app  
- rainfall_prediction_model.pkl     → Trained model  
- Rainfall.csv                      → Dataset  
- requirements.txt                  → Dependencies  
- README.md                         → Project documentation  

---

## 🧠 Model Details
- Algorithm: Random Forest 
- Preprocessing:
  - Feature scaling using StandardScaler
- Input Features:
  - pressure
  - maxtemp
  - temperature
  - mintemp
  - dewpoint
  - humidity
  - cloud
  - sunshine
  - winddirection
  - windspeed

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Streamlit App
```bash
streamlit run Rainfall_prediction_deployment.py
```

---

## 🌐 Web App Features
- Simple UI using Streamlit
- User inputs weather data
- Predicts:
  - Rainfall
  - No Rainfall

---

## 📊 Dataset
Dataset used: Rainfall.csv

---

## 🔮 Future Improvements
- Add model comparison
- Deploy online (Streamlit Cloud)
- Add visualizations
- Improve UI

