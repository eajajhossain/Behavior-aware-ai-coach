from datetime import datetime
from models.predictor import AdaptiveProductivityPredictor
from models.RL_agent import RLInterventionAgent
from models.inconsistency_detector import InconsistencyDetector
from utils.storage import DataStorage

predictor = AdaptiveProductivityPredictor()
rl_agent = RLInterventionAgent()
detector = InconsistencyDetector()
storage = DataStorage()

def run_analysis(study_hours, screen_time, sleep_hours, mood):
    features = {
        "sleep_hours": sleep_hours,
        "screen_time": screen_time,
        "focus_app_time": study_hours,
        "social_media_time": max(0, screen_time - study_hours),
        "mood": mood / 10
    }

    self_reported = {
        "study_hours": study_hours,
        "mood": mood / 10
    }

    prediction = predictor.predict(features)
    inconsistencies = detector.detect(self_reported, features)

    state = {
        "prediction": prediction["productive"],
        "confidence": prediction["confidence"],
        "inconsistencies": len(inconsistencies)
    }

    intervention = rl_agent.choose_action(state)

    storage.save_entry({
        "date": datetime.now().isoformat(),
        "features": features,
        "prediction": prediction,
        "intervention": intervention
    })

    predictor.add_training_sample(features, prediction["productive"])

    return {
        "productive": prediction["productive"],
        "score": prediction["score"],
        "confidence": prediction["confidence"],
        "intervention": intervention["name"]
    }
