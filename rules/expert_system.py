class RuleEngine:
    """Requirement B.35: Rule-based reasoning with chaining."""
    def __init__(self, data):
        self.facts = data
        self.signals = {}

    def forward_chain(self):
        """Derives signals from facts."""
        if self.facts.get('stress_level', 0) >= 4 and self.facts.get('confidence_score', 0) <= 2:
            self.signals['SOUR_LEMON'] = "Critical Stress/Confidence Gap"
        return self.signals

    def backward_chain(self):
        """Requirement B.40: Decides which question to ask next."""
        if 'attendance_rate' not in self.facts:
            return "What is your current attendance percentage?"
        return None