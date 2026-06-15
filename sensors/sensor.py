import random
from datetime import datetime


class Sensor:

    def __init__(self, sensor_id, location):

        self.sensor_id = sensor_id
        self.location = location
        self.online = True

    def generate_traffic_data(self):

        return {
            "sensor_id": self.sensor_id,
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "traffic",
            "payload": {
                "vehicle_count": random.randint(0, 100),
                "avg_speed": random.randint(10, 80)
            }
        }