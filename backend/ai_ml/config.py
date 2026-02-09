"""
Configuration for AI/ML models - Prescription reading and AI prescriber
"""

# Computer Vision Models for Prescription Reading
PRESCRIPTION_OCR_MODEL = 'pytesseract'  # Or tensorflow/keras model
PRESCRIPTION_CONFIDENCE_THRESHOLD = 0.85

# NLP Models for Prescription Analysis
NLP_LIBRARY = 'nltk'
TOKENIZER_MODEL = 'punkt'

# AI Prescriber Configuration
ML_MODEL_PATH = './models/prescriber_model.h5'
FEATURE_SCALER_PATH = './models/feature_scaler.pkl'

# OpenCV Configuration
OPENCV_FACE_CASCADE = 'haarcascade_frontalface_default.xml'

# Model Accuracy Thresholds
MIN_PRESCRIPTION_ACCURACY = 0.80
MIN_PRESCRIBER_ACCURACY = 0.75
