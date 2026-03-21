import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

def generate_student_data(n_samples=300):
    """Generates synthetic dataset for the Copilot."""
    np.random.seed(42)
    data = {
        'attendance_rate': np.random.uniform(50, 100, n_samples),
        'confidence_score': np.random.randint(1, 6, n_samples),
        'stress_level': np.random.randint(1, 6, n_samples),
        'hours_spent_weekly': np.random.uniform(5, 30, n_samples),
        'gender': np.random.choice([0, 1], n_samples) # 0: Female, 1: Male (Requirement A.27)
    }
    df = pd.DataFrame(data)
    # Logic: High stress + low attendance = High Risk (2)
    df['risk_label'] = np.where((df['attendance_rate'] < 70) & (df['stress_level'] > 3), 2, 
                       np.where(df['attendance_rate'] > 85, 0, 1))
    return df

def train_risk_model(df):
    """Trains the ML model and evaluates it (Requirement B.41)."""
    X = df[['attendance_rate', 'confidence_score', 'stress_level', 'hours_spent_weekly', 'gender']]
    y = df['risk_label']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    metrics = classification_report(y_test, y_pred)
    return model, metrics