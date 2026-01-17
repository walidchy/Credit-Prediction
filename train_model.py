import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# Load and prepare data
df = pd.read_csv('test.csv')
df = df.dropna()

# Features sans CategorieDPT qui cause des problèmes
features = [
    'age_cat',  
    'emprunteur_salaire', 
    'coemprunteur_salaire', 
    'cumul_crd_conso',  
    'nbr_credit_conso', 
    'cumul_crd_immo', 
    'nbr_credit_immo',  
    'nbr_enfants',  
    'emprunteur.situation_familiale.libelle', 
    'emprunteur.anciennete',  
    'emprunteur.dette_divers.retard_loyer', 
    'emprunteur.dette_divers.retard_impot',  
    'emprunteur.dette_divers.decouvert',  
    'emprunteur.charge.loyer',  
    'emprunteur.charge.charge_courante',  
    'emprunteur.complement.tresorerie',  
    'emprunteur.nombre_rejets', 
    'emprunteur.estimation_retraite',  
    'coemprunteur.situation_familiale.libelle', 
    'coemprunteur.anciennete',  
    'type_dossier', 
    'type_contrat_menage'
    # CategorieDPT removed
]

selected_features = features
X = df[selected_features]
y = df['est_encaisse'].map({'encaisse': 1, 'non_encaisse': 0})

# Identifier les types de colonnes
categorical_cols = X.select_dtypes(include=['object']).columns.tolist()
numeric_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()

print(f"Categorical columns ({len(categorical_cols)}): {categorical_cols}")
print(f"Numerical columns ({len(numeric_cols)}): {numeric_cols}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_cols),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
    ]
)

# Create complete pipeline with SMOTE
pipeline = ImbPipeline(steps=[
    ('preprocessor', preprocessor),
    ('smote', SMOTE(random_state=42)),
    ('classifier', LogisticRegression(max_iter=1000))
])

# Train model
pipeline.fit(X_train, y_train)

# Evaluate model
y_pred = pipeline.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))

# Save model
joblib.dump(pipeline, 'credit_model.pkl')
print("Model pipeline saved successfully!")
print("Feature names used in training:", X.columns.tolist())

# Test prediction
print("\n=== TEST PREDICTION ===")
test_data = {
    'age_cat': ['36-45'],
    'emprunteur_salaire': [3500],
    'coemprunteur_salaire': [2800],
    'cumul_crd_conso': [15000],
    'nbr_credit_conso': [2],
    'cumul_crd_immo': [200000],
    'nbr_credit_immo': [1],
    'nbr_enfants': [2],
    'emprunteur.situation_familiale.libelle': ['Marié(e)'],
    'emprunteur.anciennete': [5],
    'emprunteur.dette_divers.retard_loyer': [0],
    'emprunteur.dette_divers.retard_impot': [0],
    'emprunteur.dette_divers.decouvert': [500],
    'emprunteur.charge.loyer': [800],
    'emprunteur.charge.charge_courante': [300],
    'emprunteur.complement.tresorerie': [5000],
    'emprunteur.nombre_rejets': [0],
    'emprunteur.estimation_retraite': [2000],
    'coemprunteur.situation_familiale.libelle': ['Marié(e)'],
    'coemprunteur.anciennete': [3],
    'type_dossier': ['standard'],
    'type_contrat_menage': ['CDI']
}

test_df = pd.DataFrame(test_data)
try:
    test_pred = pipeline.predict(test_df)
    test_proba = pipeline.predict_proba(test_df)
    print("✅ Test prediction successful!")
    print("Test prediction:", test_pred[0])
    print("Test probability:", test_proba[0])
except Exception as e:
    print("❌ Test prediction failed:", str(e))