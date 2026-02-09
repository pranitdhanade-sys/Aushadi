"""
Utilities module for AI/ML prescription reading and recommendations
"""

import cv2
import numpy as np
from PIL import Image
import pytesseract
import re
from datetime import datetime


class PrescriptionReader:
    """Extract medicine information from prescription images"""
    
    def __init__(self):
        self.confidence_threshold = 0.85
        self.tesseract_config = r'--oem 3 --psm 6'
    
    def read_prescription(self, image_path):
        """
        Read prescription image and extract medicine details
        """
        try:
            # Read image
            img = cv2.imread(image_path)
            if img is None:
                return {'error': 'Cannot read image'}
            
            # Preprocess image
            processed_img = self._preprocess_image(img)
            
            # Extract text using OCR
            extracted_text = pytesseract.image_to_string(
                processed_img,
                config=self.tesseract_config
            )
            
            # Parse medicines from extracted text
            medicines = self._parse_medicines(extracted_text)
            
            return {
                'status': 'success',
                'medicines': medicines,
                'raw_text': extracted_text,
                'confidence': self.confidence_threshold
            }
        
        except Exception as e:
            return {'error': str(e)}
    
    def _preprocess_image(self, img):
        """Preprocess image for better OCR accuracy"""
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply thresholding
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(thresh, h=10)
        
        return denoised
    
    def _parse_medicines(self, text):
        """Parse medicine names and dosages from text"""
        medicines = []
        
        # Common medicine names
        medicine_patterns = [
            r'(\w+)\s+(\d+\s*mg|ml)',  # Medicine name + dosage
            r'(aspirin|ibuprofen|paracetamol|metformin|lisinopril)',
        ]
        
        for pattern in medicine_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                medicine_name = match.group(1)
                dosage = match.group(2) if len(match.groups()) > 1 else 'Unknown'
                
                medicines.append({
                    'name': medicine_name.strip(),
                    'dosage': dosage,
                    'frequency': self._extract_frequency(text),
                    'duration': self._extract_duration(text)
                })
        
        return medicines
    
    def _extract_frequency(self, text):
        """Extract dosage frequency from text"""
        patterns = ['twice daily', 'thrice daily', 'once daily', '1 time', '2 times', '3 times']
        for pattern in patterns:
            if pattern.lower() in text.lower():
                return pattern
        return 'As per doctor\'s advice'
    
    def _extract_duration(self, text):
        """Extract medication duration from text"""
        pattern = r'for\s+(\d+)\s+(days|weeks|months)'
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return f"{match.group(1)} {match.group(2)}"
        return 'Not specified'


class MedicineRecommender:
    """AI-based medicine recommendation system"""
    
    def __init__(self):
        self.medicines_db = {}
    
    def recommend_medicines(self, symptoms, age_group, medical_history, allergies):
        """
        Recommend medicines based on symptoms and user profile
        """
        recommendations = []
        
        # Map symptoms to conditions
        condition_map = {
            'headache': ['aspirin', 'ibuprofen', 'paracetamol'],
            'fever': ['paracetamol', 'ibuprofen'],
            'cold': ['cetirizine', 'loratadine'],
            'allergy': ['cetirizine', 'fexofenadine'],
            'diabetes': ['metformin', 'insulin'],
            'hypertension': ['lisinopril', 'amlodipine'],
        }
        
        for symptom in symptoms:
            if symptom.lower() in condition_map:
                recommendations.extend(condition_map[symptom.lower()])
        
        # Filter by age group and medical history
        filtered_recommendations = self._filter_by_profile(
            recommendations, age_group, medical_history, allergies
        )
        
        return {
            'status': 'success',
            'recommendations': filtered_recommendations,
            'disclaimer': 'Consult with a doctor before taking any medication'
        }
    
    def _filter_by_profile(self, medicines, age_group, history, allergies):
        """Filter medicines based on user profile"""
        safe_medicines = []
        
        allergies_list = allergies.split(',') if allergies else []
        
        for medicine in medicines:
            # Check for allergies
            if any(allergy.lower() in medicine.lower() for allergy in allergies_list):
                continue
            
            # Check for contraindications
            if not self._check_contraindications(medicine, history):
                continue
            
            safe_medicines.append({
                'name': medicine,
                'age_group': age_group,
                'recommended': True
            })
        
        return safe_medicines
    
    def _check_contraindications(self, medicine, medical_history):
        """Check for medicine contraindications"""
        contraindications = {
            'aspirin': ['bleeding_disorder', 'ulcer'],
            'metformin': ['kidney_disease', 'liver_disease'],
        }
        
        medicine_lower = medicine.lower()
        for med, contra in contraindications.items():
            if med in medicine_lower:
                for condition in contra:
                    if condition in medical_history.lower():
                        return False
        
        return True


# Export utilities
prescription_reader = PrescriptionReader()
medicine_recommender = MedicineRecommender()
