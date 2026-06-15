from sensors.sensor import Sensor


class SensorManager:

    def __init__(self):

        self.sensors = []

    def create_sensors(self, count):

        for i in range(count):

            sensor = Sensor(
                sensor_id=f"CAM_{i:04}",
                location=f"JUNCTION_{i}"
            )

            self.sensors.append(sensor)