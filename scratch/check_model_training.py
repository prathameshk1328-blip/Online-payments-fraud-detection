import pickle
import os

model_path = r'd:\online payments fraud detection\online payments fraud detection\training\payments.pkl'
try:
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    print("Model loaded successfully")
except Exception as e:
    print(f"Error loading model: {e}")
