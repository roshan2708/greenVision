# 🌱 GREEN VISION – AI Environmental Monitoring System 🌍

A completely functioning, intelligent environmental and agricultural monitoring platform. This system leverages deep learning (MobileNetV2) and robust machine learning (RandomForestRegressor) to tackle real-world problems.

## ✨ Features
1. **🌿 Plant Disease Detection**: Upload leaf images to instantly detect diseases (Healthy, Leaf Spot, Powdery Mildew) powered by a dynamically trained MobileNetV2 architecture.
2. **💨 Air Quality Index (AQI) Prediction**: Utilizing a RandomForestRegressor, predict air quality from custom environmental inputs (Temperature, Humidity, CO2).
3. **📊 Interactive Dashboard**: Animated Weekly AQI data visualized beautifully using Chart.js.
4. **🎨 Modern Glassmorphism UI**: Beautiful, dark-mode ready UI built without external CSS frameworks to deliver a premium startup feel.

## 🚀 How to Run Locally

### Prerequisites
- Python 3.8 to 3.11 recommended

### Step-by-Step Instructions

1. **Clone this repository** (or navigate to this folder).
2. **Install all dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application:**
   ```bash
   python app.py
   ```

*Note: The first time you run `app.py`, the AI models will dynamically generate synthetic data and train themselves before the server starts! Sit tight for a few seconds.*

## 🛠️ Built With...
- **Backend**: Python, Flask
- **Machine Learning**: TensorFlow / Keras (MobileNetV2), Scikit-learn (RandomForest)
- **Frontend**: HTML5, Vanilla JavaScript, CSS3 (Custom Glassmorphism Design)
- **Data Visualization**: Chart.js
# greenVision
