# 🛡️ Online Payments Fraud Detection AI

![SafePay AI Banner](flask/static/premium_bg.png)

## 📌 Project Overview
SafePay AI is a state-of-the-art fraud detection system designed to identify fraudulent transactions in real-time. Using advanced Machine Learning algorithms, the system analyzes transaction patterns to distinguish between legitimate activities and potential threats with high precision.

The project features a premium, responsive web interface built with Flask and a high-performance backend powered by Scikit-Learn.

## ✨ Key Features
- **Real-time Prediction**: Instant analysis of transaction data using a pre-trained Decision Tree model.
- **Interactive UI**: A modern, glassmorphism-inspired interface for a premium user experience.
- **Sample Data Injection**: One-click random data filling to test the system with real-world fraud and safe samples.
- **Comprehensive Analytics**: Handles various transaction types including CASH_IN, CASH_OUT, DEBIT, PAYMENT, and TRANSFER.
- **Robust Preprocessing**: Implements double log transformations for financial data normalization.

## 🛠️ Technology Stack
- **Backend**: Python, Flask
- **Machine Learning**: Scikit-Learn, Pandas, NumPy
- **Frontend**: HTML5, Vanilla CSS3 (Modern Glassmorphism Design)
- **Data Source**: Synthetic Financial Datasets (PaySim)

## 📂 Project Structure
```text
├── data/                       # Dataset directory
│   └── PS_20174392719_...csv   # Raw transaction data (500MB+)
├── training/                   # Model training assets
│   ├── ONLINE PAYMENTS...ipynb # Jupyter notebook for training
│   └── payments.pkl            # Original model backup
├── flask/                      # Web application
│   ├── app.py                  # Main Flask application
│   ├── payments.pkl            # Active model (optimized for current env)
│   ├── static/                 # CSS, Images, and JSON samples
│   └── templates/              # HTML templates (Home, Predict, Result)
└── README.md                   # Project documentation
```

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- pip (Python package manager)

### 2. Installation
Clone the repository and install the required dependencies:
```bash
pip install flask pandas numpy scikit-learn
```

### 3. Running the Application
Navigate to the `flask` directory and start the server:
```bash
cd flask
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

## 📊 Model Information
The core detection engine is a **Decision Tree Classifier** trained on the PaySim dataset. 
- **Input Features**: Step, Type, Amount, Old/New Balance Origin, Old/New Balance Destination.
- **Preprocessing**: Logarithmic scaling is applied to the `amount` feature to handle the wide range of transaction values.
- **Accuracy**: Optimized for high recall to ensure fraudulent transactions are captured effectively.

## 🎨 UI Design
The application uses a "Premium Dark" design system:
- **Glassmorphism**: Transparent, blurred cards for a modern look.
- **Dynamic Feedback**: Visual cues (Red/Green) for fraud and safe results.
- **Responsive**: Seamless experience on desktop, tablet, and mobile.

## 📄 License
This project is for educational and research purposes in the field of financial security and AI.
