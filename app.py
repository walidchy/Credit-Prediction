from flask import Flask, request, jsonify
import joblib
import pandas as pd
from flask_cors import CORS
import traceback

app = Flask(__name__)
CORS(app) 

# Load the pipeline
try:
    pipeline = joblib.load('credit_model.pkl')
    print("✅ Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    pipeline = None

@app.route('/')
def home():
    return "Flask API is running successfully!"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if pipeline is None:
            return jsonify({"error": "Model not loaded"}), 500
            
        data = request.get_json()
        print("Received data:", data)
        
        # Create DataFrame with all required features
        features_dict = {
            'age_cat': str(data.get('age_cat', '')),
            'emprunteur_salaire': float(data.get('emprunteur_salaire', 0)),
            'coemprunteur_salaire': float(data.get('coemprunteur_salaire', 0)),
            'cumul_crd_conso': float(data.get('cumul_crd_conso', 0)),
            'nbr_credit_conso': float(data.get('nbr_credit_conso', 0)),
            'cumul_crd_immo': float(data.get('cumul_crd_immo', 0)),
            'nbr_credit_immo': float(data.get('nbr_credit_immo', 0)),
            'nbr_enfants': float(data.get('nbr_enfants', 0)),
            'emprunteur.situation_familiale.libelle': str(data.get('emprunteur.situation_familiale.libelle', '')),
            'emprunteur.anciennete': float(data.get('emprunteur.anciennete', 0)),
            'emprunteur.dette_divers.retard_loyer': float(data.get('emprunteur.dette_divers.retard_loyer', 0)),
            'emprunteur.dette_divers.retard_impot': float(data.get('emprunteur.dette_divers.retard_impot', 0)),
            'emprunteur.dette_divers.decouvert': float(data.get('emprunteur.dette_divers.decouvert', 0)),
            'emprunteur.charge.loyer': float(data.get('emprunteur.charge.loyer', 0)),
            'emprunteur.charge.charge_courante': float(data.get('emprunteur.charge.charge_courante', 0)),
            'emprunteur.complement.tresorerie': float(data.get('emprunteur.complement.tresorerie', 0)),
            'emprunteur.nombre_rejets': float(data.get('emprunteur.nombre_rejets', 0)),
            'emprunteur.estimation_retraite': float(data.get('emprunteur.estimation_retraite', 0)),
            'coemprunteur.situation_familiale.libelle': str(data.get('coemprunteur.situation_familiale.libelle', '')),
            'coemprunteur.anciennete': float(data.get('coemprunteur.anciennete', 0)),
            'type_dossier': str(data.get('type_dossier', '')),
            'type_contrat_menage': str(data.get('type_contrat_menage', '')),
            'CategorieDPT': str(data.get('CategorieDPT', ''))
        }
        
        features_df = pd.DataFrame([features_dict])
        print("DataFrame created:", features_df.dtypes)
        
        # Make prediction
        prediction = pipeline.predict(features_df)[0]
        proba = pipeline.predict_proba(features_df)[0][1]

        result = {
            "prediction": int(prediction),
            "probability": round(float(proba), 4),
            "message": "Client peut payer" if prediction == 1 else "Client ne peut pas payer"
        }

        print("Prediction result:", result)
        return jsonify(result)

    except Exception as e:
        error_details = traceback.format_exc()
        print(f"Error in prediction: {str(e)}")
        print(f"Error details: {error_details}")
        return jsonify({"error": str(e), "details": "Check server logs for more information"}), 400

@app.route('/features', methods=['GET'])
def get_features():
    """Endpoint to get expected features"""
    features = [
        'age_cat', 'emprunteur_salaire', 'coemprunteur_salaire', 
        'cumul_crd_conso', 'nbr_credit_conso', 'cumul_crd_immo', 
        'nbr_credit_immo', 'nbr_enfants', 
        'emprunteur.situation_familiale.libelle', 'emprunteur.anciennete', 
        'emprunteur.dette_divers.retard_loyer', 'emprunteur.dette_divers.retard_impot', 
        'emprunteur.dette_divers.decouvert', 'emprunteur.charge.loyer', 
        'emprunteur.charge.charge_courante', 'emprunteur.complement.tresorerie', 
        'emprunteur.nombre_rejets', 'emprunteur.estimation_retraite', 
        'coemprunteur.situation_familiale.libelle', 'coemprunteur.anciennete', 
        'type_dossier', 'type_contrat_menage', 'CategorieDPT'
    ]
    return jsonify({"features": features})

if __name__ == '__main__':
    app.run(debug=True, port=5000)