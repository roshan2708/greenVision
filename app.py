import os
import time
import numpy as np
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from PIL import Image
import tensorflow as tf
import joblib

# Ensure models are trained
from models.train_models import ensure_models_exist, MODELS_DIR, AQI_MODEL_PATH, PLANT_MODEL_PATH

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16 MB max

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Pre-load models if they exist, or train and load
ensure_models_exist()
aqi_model = joblib.load(AQI_MODEL_PATH)
plant_model = tf.keras.models.load_model(PLANT_MODEL_PATH)

PLANT_CLASSES = ["Healthy", "Leaf Spot", "Powdery Mildew"]
REMEDIES = {
    "Healthy": "Your plant is in great shape! Keep up the good work. Maintain steady watering and sunlight.",
    "Leaf Spot": "Ensure good air circulation, remove affected leaves, and consider applying a copper-based fungicide.",
    "Powdery Mildew": "Apply neem oil or sulfur-based fungicide. Avoid overhead watering and improve sunlight exposure."
}

def predict_plant_disease(img_path):
    img = Image.open(img_path).convert('RGB')
    img = img.resize((224, 224))
    img_array = np.array(img, dtype=np.float32)
    # MobileNetV2 usually expects inputs scaled, we'll pass as-is since trained on [0, 255] randomly generator data
    img_array = np.expand_dims(img_array, axis=0)
    
    preds = plant_model.predict(img_array)
    class_idx = np.argmax(preds[0])
    confidence = float(np.max(preds[0])) * 100
    
    return PLANT_CLASSES[class_idx], confidence

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict_plant', methods=['POST'])
def predict_plant_route():
    if 'file' not in request.files:
        return render_template('index.html', error='No file part')
    
    file = request.files['file']
    if file.filename == '':
        return render_template('index.html', error='No selected file')
        
    if file:
        filename = secure_filename(file.filename)
        # add timestamp to filename to avoid overwrites
        ts = str(int(time.time()))
        filename = f"{ts}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        disease, conf = predict_plant_disease(filepath)
        remedy = REMEDIES.get(disease, "")
        
        return render_template('result.html', 
                               type="plant",
                               disease=disease, 
                               confidence=f"{conf:.2f}",
                               remedy=remedy,
                               img_path=f"uploads/{filename}")

@app.route('/predict_aqi', methods=['POST'])
def predict_aqi_route():
    try:
        temp = float(request.form.get('temperature', 25))
        humidity = float(request.form.get('humidity', 50))
        co2 = float(request.form.get('co2', 400))
        
        input_data = np.array([[temp, humidity, co2]])
        aqi_pred = aqi_model.predict(input_data)[0]
        
        if aqi_pred <= 50:
            category, color = "Good", "#2ecc71"
        elif aqi_pred <= 100:
            category, color = "Moderate", "#f39c12"
        else:
            category, color = "Unhealthy", "#e74c3c"
            
        return render_template('result.html', 
                               type="aqi",
                               aqi=f"{aqi_pred:.1f}", 
                               category=category,
                               color=color,
                               temp=temp,
                               humidity=humidity,
                               co2=co2)
    except Exception as e:
        return render_template('index.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
