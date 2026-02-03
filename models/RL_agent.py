class RLInterventionAgent:
    def __init__(self):
        self.actions = [
            {"name": "Reduce screen time today"},
            {"name": "Take a short break"},
            {"name": "Sleep earlier tonight"},
            {"name": "Great job, keep it up"}
        ]

    def choose_action(self, state):
        if not state["prediction"]:
            return self.actions[0]
        if state["confidence"] > 0.7:
            return self.actions[3]
        return self.actions[1]
