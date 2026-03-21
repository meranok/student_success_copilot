from ml.predictor import generate_student_data, train_risk_model
from planner.search import a_star_planner, fruit_tasks
from rules.expert_system import RuleEngine
import numpy as np

def run_system_demo(scenario="normal"):
    print(f"\n--- RUNNING DEMO: {scenario.upper()} USER ---")
    
    # 1. ML Setup
    df = generate_student_data()
    model, report = train_risk_model(df)
    
    # 2. Scenarios (Requirement 2.B)
    if scenario == "at_risk":
        user_data = {'attendance_rate': 55, 'confidence_score': 2, 'stress_level': 5, 'hours_spent_weekly': 5, 'gender': 1}
    else:
        user_data = {'attendance_rate': 95, 'confidence_score': 5, 'stress_level': 1, 'hours_spent_weekly': 20, 'gender': 0}
    
    # 3. Rules & Chaining
    engine = RuleEngine(user_data)
    print(f"Rule Engine Signals: {engine.forward_chain()}")
    
    # 4. A* Planning
    plan = a_star_planner(fruit_tasks)
    print(f"A* Optimized Schedule: {plan}")
    
    # 5. ML Prediction
    feat = np.array([[user_data['attendance_rate'], user_data['confidence_score'], 
                      user_data['stress_level'], user_data['hours_spent_weekly'], user_data['gender']]])
    risk_idx = model.predict(feat)[0]
    print(f"ML Predicted Risk: {['Low', 'Medium', 'High'][risk_idx]}")

if __name__ == "__main__":
    run_system_demo("normal")
    run_system_demo("at_risk")