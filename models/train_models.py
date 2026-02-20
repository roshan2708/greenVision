import os
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import joblib
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.models import Model
from tensorflow.keras.utils import to_categorical

MODELS_DIR = os.path.dirname(os.path.abspath(__file__))
AQI_MODEL_PATH = os.path.join(MODELS_DIR, 'aqi_model.pkl')
PLANT_MODEL_PATH = os.path.join(MODELS_DIR, 'plant_model.h5')

def train_aqi_model():
    print("Training AQI model...")
    # Generate synthetic training data
    # Features: Temp (10-40), Humidity (20-90), CO2 (300-1000)
    np.random.seed(42)
    X = np.random.rand(100, 3)
    X[:, 0] = X[:, 0] * 30 + 10  # Temp
    X[:, 1] = X[:, 1] * 70 + 20  # Humidity
    X[:, 2] = X[:, 2] * 700 + 300 # CO2
    
    # Target AQI logic: correlation with higher CO2, high hum/temp
    y = X[:, 2] * 0.1 + X[:, 0] * 1.5 + X[:, 1] * 0.5 + np.random.randn(100) * 10
    
    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X, y)
    
    joblib.dump(model, AQI_MODEL_PATH)
    print("AQI model saved successfully.")

def train_plant_model():
    print("Training Plant Disease model (Transfer Learning)...")
    # Synthetic classes: 0 - Healthy, 1 - Leaf Spot, 2 - Powdery Mildew
    num_classes = 3
    
    # Very small synthetic dataset for fast runtime training
    X_train = np.random.rand(6, 224, 224, 3) * 255
    y_train = np.array([0, 1, 2, 0, 1, 2])
    y_train_cat = to_categorical(y_train, num_classes)
    
    base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    base_model.trainable = False # Freeze base model
    
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(64, activation='relu')(x)
    predictions = Dense(num_classes, activation='softmax')(x)
    
    model = Model(inputs=base_model.input, outputs=predictions)
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    
    print("Fitting model with synthetic data...")
    model.fit(X_train, y_train_cat, epochs=1, batch_size=2, verbose=0)
    
    model.save(PLANT_MODEL_PATH)
    print("Plant model saved successfully.")

def ensure_models_exist():
    # Only train if they don't exist
    if not os.path.exists(AQI_MODEL_PATH):
        train_aqi_model()
    if not os.path.exists(PLANT_MODEL_PATH):
        train_plant_model()

if __name__ == "__main__":
    ensure_models_exist()
