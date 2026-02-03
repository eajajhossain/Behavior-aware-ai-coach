class InconsistencyDetector:
    def detect(self, self_reported, device_data):
        inconsistencies = []

        if abs(self_reported["study_hours"] - device_data["focus_app_time"]) > 2:
            inconsistencies.append("Study time mismatch")

        return inconsistencies
