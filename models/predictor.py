class AdaptiveProductivityPredictor:
    def __init__(self):
        self.samples = []

    def predict(self, features):
        score = 0.0
        score += features["sleep_hours"] / 8
        score += features["focus_app_time"] / 6
        score -= features["screen_time"] / 10

        score = max(0.0, min(1.0, score))

        return {
            "productive": score >= 0.5,
            "score": score,
            "confidence": 0.5 + abs(score - 0.5)
        }

    def add_training_sample(self, features, label):
        self.samples.append((features, label))
