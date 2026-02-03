import random

class DataGenerator:
    @staticmethod
    def generate_device_data():
        return {
            "screen_time": random.uniform(4, 10),
            "focus_app_time": random.uniform(1, 6),
            "social_media_time": random.uniform(1, 4),
            "sleep_hours": random.uniform(5, 8)
        }
