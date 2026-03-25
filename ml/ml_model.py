import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, accuracy_score
from typing import Tuple, Any

class StudentRiskPredictor:
    """
    Advanced Machine Learning Module for Academic Risk Assessment.
    Uses a Decision Tree Classifier with Entropy-based splitting.
    """
    def __init__(self, samples: int = 500):
        self.samples = samples
        self.model = DecisionTreeClassifier(criterion='entropy', max_depth=7, random_state=42)
        self.feature_names = ['workload', 'stress', 'confidence', 'study_time', 'gender', 'attendance']

    def generate_advanced_dataset(self) -> pd.DataFrame:
        """Part 4.1: Generates a high-volume synthetic dataset for training."""
        np.random.seed(42)
        data = {
            'workload': np.random.randint(1, 11, self.samples),
            'stress': np.random.randint(1, 11, self.samples),
            'confidence': np.random.randint(1, 11, self.samples),
            'study_time': np.random.uniform(1, 12, self.samples),
            'gender': np.random.choice([0, 1], self.samples),
            'attendance': np.random.randint(20, 101, self.samples)
        }
        df = pd.DataFrame(data)
        
        # Complex Logic Labeling (Ensures the AI learns real patterns)
        def label_logic(row):
            # Calculate a 'Failure Probability' score
            score = (row['workload'] * 0.35) + (row['stress'] * 0.35) - \
                    (row['confidence'] * 0.2) - (row['study_time'] * 0.1)
            
            # Forced High Risk for low attendance (Academic Regulation Rule)
            if row['attendance'] < 45 or score > 6.5:
                return 2  # High Risk
            elif score > 3.5:
                return 1  # Medium Risk
            return 0      # Low Risk

        df['risk_label'] = df.apply(label_logic, axis=1)
        return df

    def train_and_evaluate(self) -> Tuple[Any, str, float]:
        """Part 4.2 & 4.3: Trains the model and returns performance metrics."""
        df = self.generate_advanced_dataset()
        X = df[self.feature_names]
        y = df['risk_label']
        
        # 80/20 Train-Test Split (Standard Academic Requirement)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        self.model.fit(X_train, y_train)
        
        # Generate Professional Metrics
        y_pred = self.model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        report = classification_report(y_test, y_pred, target_names=['Low', 'Medium', 'High'], zero_division=0)
        
        return self.model, report, acc

def train_student_model():
    """Wrapper function for main.py integration."""
    predictor = StudentRiskPredictor()
    return predictor.train_and_evaluate()