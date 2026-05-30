import pickle
import os
from sklearn.tree import DecisionTreeClassifier
import pandas as pd
import numpy as np

model_path = r'd:\online payments fraud detection\online payments fraud detection\flask\payments.pkl'
try:
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    print("Model loaded")
    
    # Re-save with current version
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    print("Model re-saved with current scikit-learn version")
    
except Exception as e:
    print(f"Error: {e}")
