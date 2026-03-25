def get_user_inputs():
    """Part 1: Input Collection with Validation."""
    print("--- 🎓 WELCOME TO STUDENT SUCCESS COPILOT ---")
    inputs = {}
    try:
        inputs['workload'] = int(input("Enter Workload (1-10): "))
        inputs['stress'] = int(input("Enter Stress Level (1-10): "))
        inputs['confidence'] = int(input("Enter Confidence (1-10): "))
        inputs['study_time'] = float(input("Enter Available Hours/Day: "))
        inputs['deadline'] = int(input("Days until nearest deadline: "))
        inputs['gender'] = int(input("Gender (0: Female, 1: Male): "))
    except ValueError:
        print("Invalid input. Defaulting to medium values.")
        return {'workload': 5, 'stress': 5, 'confidence': 5, 'study_time': 4, 'deadline': 5, 'gender': 0}
    return inputs

def show_final_output(risk_label, rules, plan):
    """Part 6: Final Integrated Output Format."""
    print("\n" + "="*40)
    print("      FINAL STUDENT SUCCESS REPORT      ")
    print("="*40)
    print(f"Prediction: {risk_label} Academic Risk")
    print("\nReasoning (Rules Triggered):")
    for r in rules:
        print(f" - {r}")
    print("\nOptimized Study Plan (A*):")
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    for i, task in enumerate(plan):
        if i < len(days):
            print(f" - {days[i]}: {task.replace('_', ' ').title()}")
    print("="*40)