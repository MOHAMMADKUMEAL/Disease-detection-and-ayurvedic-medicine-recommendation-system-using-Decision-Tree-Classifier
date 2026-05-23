from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# =====================================================
# SYMPTOMS + DISEASES + AYURVEDIC REMEDIES
# =====================================================

symptoms_data = {

    "symptoms": [

        "fever",
        "cough",
        "fatigue",
        "difficulty_breathing",
        "body_ache",
        "headache",
        "sore_throat",
        "runny_nose",
        "loss_of_taste",
        "nausea",
        "joint_pain",
        "skin_rash",
        "constipation",
        "diarrhea",
        "indigestion",
        "anxiety",
        "insomnia",
        "dizziness",
        "back_pain",
        "stomach_pain",
        "hair_loss",
        "weight_loss",
        "high_blood_pressure",
        "diabetes_symptoms",
        "arthritis_pain",
        "itching"

    ],

    "remedies": {

        "Common Cold": {

            "medicines": [
                "Sitopaladi Churna",
                "Talisadi Churna",
                "Tribhuvan Kirti Ras"
            ],

            "dosage": "1/2 teaspoon twice daily with honey",

            "duration": "7-10 days",

            "precautions": [
                "Avoid cold foods",
                "Drink warm water",
                "Take proper rest"
            ]
        },

        "Flu": {

            "medicines": [
                "Sudarsana Churna",
                "Godanti Bhasma",
                "Tribhuvan Kirti Ras"
            ],

            "dosage": "250-500mg twice daily",

            "duration": "5-7 days",

            "precautions": [
                "Stay hydrated",
                "Take adequate rest",
                "Avoid oily foods"
            ]
        },

        "COVID-19": {

            "medicines": [
                "Consult healthcare provider"
            ],

            "dosage": "As prescribed",

            "duration": "As advised",

            "precautions": [
                "Monitor oxygen levels",
                "Seek immediate medical help",
                "Follow isolation protocols"
            ]
        },

        "Bronchitis": {

            "medicines": [
                "Sitopaladi Churna",
                "Talisadi Churna",
                "Yashti Madhu"
            ],

            "dosage": "1/2 teaspoon twice daily",

            "duration": "14 days",

            "precautions": [
                "Avoid smoking",
                "Use steam inhalation",
                "Rest properly"
            ]
        },

        "Sinusitis": {

            "medicines": [
                "Anu Taila",
                "Haridra Khanda",
                "Tribhuvan Kirti Ras"
            ],

            "dosage": "As directed",

            "duration": "7-14 days",

            "precautions": [
                "Avoid dust",
                "Steam inhalation recommended",
                "Keep head elevated"
            ]
        },

        "Digestive Issues": {

            "medicines": [
                "Avipattikar Churna",
                "Hingvashtak Churna",
                "Amapachan Vati"
            ],

            "dosage": "1/2 teaspoon before meals",

            "duration": "15-30 days",

            "precautions": [
                "Avoid spicy foods",
                "Eat light meals",
                "Stay hydrated"
            ]
        },

        "Arthritis": {

            "medicines": [
                "Maharasnadi Kwath",
                "Yograj Guggulu",
                "Ashwagandha Churna"
            ],

            "dosage": "As directed",

            "duration": "2-3 months",

            "precautions": [
                "Avoid cold weather",
                "Do light exercise",
                "Keep joints warm"
            ]
        },

        "Skin Conditions": {

            "medicines": [
                "Neem Capsules",
                "Manjishthadi Kwath",
                "Gandhak Rasayan"
            ],

            "dosage": "As directed",

            "duration": "1-2 months",

            "precautions": [
                "Avoid scratching",
                "Keep skin clean",
                "Avoid chemical soaps"
            ]
        },

        "Diabetes": {

            "medicines": [
                "Gudmar Churna",
                "Jamun Powder",
                "Chandraprabha Vati"
            ],

            "dosage": "As directed",

            "duration": "Long-term",

            "precautions": [
                "Monitor sugar levels",
                "Exercise regularly",
                "Avoid sugar-rich foods"
            ]
        },

        "Hypertension": {

            "medicines": [
                "Arjuna Powder",
                "Sarpagandha Powder",
                "Jatamansi"
            ],

            "dosage": "As directed",

            "duration": "Long-term",

            "precautions": [
                "Reduce salt intake",
                "Exercise moderately",
                "Avoid stress"
            ]
        },

        "Anxiety": {

            "medicines": [
                "Brahmi Vati",
                "Ashwagandha Churna",
                "Jatamansi Powder"
            ],

            "dosage": "As directed",

            "duration": "2-3 months",

            "precautions": [
                "Practice meditation",
                "Avoid caffeine",
                "Sleep properly"
            ]
        },

        "Depression": {

            "medicines": [
                "Brahmi Vati",
                "Ashwagandha",
                "Jyotishmati Oil"
            ],

            "dosage": "As directed",

            "duration": "3-6 months",

            "precautions": [
                "Exercise regularly",
                "Maintain daily routine",
                "Get sunlight exposure"
            ]
        },

        "Insomnia": {

            "medicines": [
                "Tagara Powder",
                "Jatamansi Powder",
                "Shankhapushpi"
            ],

            "dosage": "Before bedtime",

            "duration": "1-2 months",

            "precautions": [
                "Avoid screens at night",
                "Sleep on time",
                "Practice relaxation"
            ]
        },

        "Migraine": {

            "medicines": [
                "Godanti Bhasma",
                "Pathyadi Kwath",
                "Shirashooladi Vajra Ras"
            ],

            "dosage": "As directed",

            "duration": "1-2 months",

            "precautions": [
                "Avoid trigger foods",
                "Sleep properly",
                "Avoid stress"
            ]
        },

        "Allergies": {

            "medicines": [
                "Haridra Khanda",
                "Sitopaladi Churna",
                "Mahasudarshan Churna"
            ],

            "dosage": "Twice daily",

            "duration": "During allergy season",

            "precautions": [
                "Avoid allergens",
                "Keep surroundings clean",
                "Wear mask if needed"
            ]
        }

    }

}

# =====================================================
# DISEASE TRAINING DATA
# =====================================================

training_data = [

    {
        "disease": "Common Cold",
        "symptoms": [
            "cough",
            "runny_nose",
            "sore_throat"
        ]
    },

    {
        "disease": "Flu",
        "symptoms": [
            "fever",
            "body_ache",
            "fatigue",
            "headache"
        ]
    },

    {
        "disease": "COVID-19",
        "symptoms": [
            "fever",
            "cough",
            "difficulty_breathing",
            "loss_of_taste",
            "fatigue"
        ]
    },

    {
        "disease": "Bronchitis",
        "symptoms": [
            "cough",
            "difficulty_breathing",
            "fatigue"
        ]
    },

    {
        "disease": "Sinusitis",
        "symptoms": [
            "headache",
            "runny_nose",
            "sore_throat"
        ]
    },

    {
        "disease": "Digestive Issues",
        "symptoms": [
            "stomach_pain",
            "indigestion",
            "constipation",
            "diarrhea",
            "nausea"
        ]
    },

    {
        "disease": "Arthritis",
        "symptoms": [
            "joint_pain",
            "back_pain",
            "arthritis_pain",
            "fatigue"
        ]
    },

    {
        "disease": "Skin Conditions",
        "symptoms": [
            "skin_rash",
            "itching"
        ]
    },

    {
        "disease": "Diabetes",
        "symptoms": [
            "weight_loss",
            "fatigue",
            "diabetes_symptoms"
        ]
    },

    {
        "disease": "Hypertension",
        "symptoms": [
            "high_blood_pressure",
            "headache",
            "dizziness"
        ]
    },

    {
        "disease": "Anxiety",
        "symptoms": [
            "anxiety",
            "insomnia",
            "dizziness"
        ]
    },

    {
        "disease": "Depression",
        "symptoms": [
            "fatigue",
            "anxiety",
            "insomnia"
        ]
    },

    {
        "disease": "Insomnia",
        "symptoms": [
            "insomnia",
            "fatigue"
        ]
    },

    {
        "disease": "Migraine",
        "symptoms": [
            "headache",
            "nausea",
            "dizziness"
        ]
    },

    {
        "disease": "Allergies",
        "symptoms": [
            "runny_nose",
            "cough",
            "skin_rash"
        ]
    }

]

# =====================================================
# HOME ROUTE
# =====================================================

@app.route('/')

def home():

    return render_template(

        'index.html',

        symptoms=symptoms_data["symptoms"]

    )

# =====================================================
# PREDICT ROUTE
# =====================================================

@app.route('/predict', methods=['POST'])

def predict():

    data = request.json

    selected_symptoms = data.get('symptoms', [])

    # ----------------------------------------
    # DISEASE SCORE CALCULATION
    # ----------------------------------------

    disease_scores = {}

    for item in training_data:

        disease = item["disease"]

        matching_count = len(

            set(selected_symptoms) &

            set(item["symptoms"])

        )

        disease_scores[disease] = matching_count

    # ----------------------------------------
    # BEST MATCH
    # ----------------------------------------

    predicted_disease = max(

        disease_scores,

        key=disease_scores.get

    )

    max_score = disease_scores[predicted_disease]

    # ----------------------------------------
    # NO MATCH FOUND
    # ----------------------------------------

    if max_score == 0:

        return jsonify({

            "predicted_disease": "No disease detected",

            "confidence_score": "0%",

            "selected_symptoms": selected_symptoms,

            "remedies": {

                "medicines": [
                    "Consult Doctor"
                ],

                "dosage": "As prescribed",

                "duration": "As advised",

                "precautions": [
                    "No sufficient symptoms detected"
                ]

            }

        })

    # ----------------------------------------
    # CONFIDENCE SCORE
    # ----------------------------------------

    total_disease_symptoms = len(

        next(

            item["symptoms"]

            for item in training_data

            if item["disease"] == predicted_disease

        )

    )

    confidence = round(

        (max_score / total_disease_symptoms) * 100,

        2

    )

    # ----------------------------------------
    # REMEDY INFORMATION
    # ----------------------------------------

    remedy_info = symptoms_data["remedies"].get(

        predicted_disease,

        {

            "medicines": [
                "Consult Doctor"
            ],

            "dosage": "As prescribed",

            "duration": "As advised",

            "precautions": [
                "Seek medical advice"
            ]

        }

    )

    # ----------------------------------------
    # RETURN RESPONSE
    # ----------------------------------------

    return jsonify({

        "predicted_disease": predicted_disease,

        "confidence_score": f"{confidence}%",

        "selected_symptoms": selected_symptoms,

        "remedies": remedy_info,

        "warning": "Educational purpose only. Please consult a doctor for proper diagnosis."

    })

# =====================================================
# RUN APP
# =====================================================

if __name__ == '__main__':

    app.run(debug=True)