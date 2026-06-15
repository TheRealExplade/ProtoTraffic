import json
import time

from sensors.sensor_manager import SensorManager
from mqtt.publisher import Publisher


with open("config/city.json") as f:

    config = json.load(f)

manager = SensorManager()

manager.create_sensors(
    config["sensor_count"]
)

publisher = Publisher(
    config["mqtt_host"],
    config["mqtt_port"]
)

while True:

    for sensor in manager.sensors:

        data = sensor.generate_traffic_data()

        publisher.publish(
            "city/traffic",
            data
        )

        print(data)

    time.sleep(
        config["publish_interval"]
    )