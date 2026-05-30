import pickle
import os
import pandas as pd
import numpy as np

model_path = r'd:\online payments fraud detection\online payments fraud detection\flask\payments.pkl'
try:
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    print("Model loaded successfully")
    
    # Mock data
    feature_names = ['step', 'type', 'amount', 'oldbalanceOrg', 
                   'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest']
    # Example values
    step = 1
    type_val = 1 # CASH_OUT
    amount = 1000
    oldbalanceOrg = 2000
    newbalanceOrig = 1000
    oldbalanceDest = 0
    newbalanceDest = 1000
    
    amount_transformed = np.log1p(np.log1p(amount))
    
    features = pd.DataFrame([[
        step, 
        type_val, 
        amount_transformed, 
        oldbalanceOrg, 
        newbalanceOrig, 
        oldbalanceDest, 
        newbalanceDest
    ]], columns=feature_names)
    
    prediction = model.predict(features)
    print(f"Prediction: {prediction}")
    
except Exception as e:
    print(f"Error: {e}")
