# Ayurvedic Health Advisor

A machine learning-based web application for disease detection and Ayurvedic medicine recommendations using Decision Tree Classifier.

## Features

- Interactive symptom input interface
- Disease detection using Decision Tree Classifier
- Ayurvedic medicine recommendations
- User-friendly web interface
- Real-time diagnosis and treatment suggestions

## Setup and Installation

1. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your web browser and navigate to `http://localhost:5000`

## Usage

1. Select your symptoms from the provided checklist
2. Click "Analyze Symptoms" to get disease prediction
3. View the detected disease and recommended Ayurvedic treatments

## Important Note

This is a demonstration system and should not be used as a substitute for professional medical advice. Always consult with qualified healthcare practitioners for proper diagnosis and treatment.

## Technical Details

- Backend: Python Flask
- ML Algorithm: Decision Tree Classifier
- Frontend: HTML, Bootstrap, JavaScript
- Data: Synthetic training data (replace with real medical data in production)

## Future Improvements

- Add more comprehensive symptom dataset
- Implement advanced ML algorithms
- Add user authentication
- Include detailed Ayurvedic treatment descriptions
- Add multi-language support
