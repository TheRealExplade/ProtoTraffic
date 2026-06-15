import json
import paho.mqtt.client as mqtt


class Publisher:

    def __init__(self, host, port):

        self.client = mqtt.Client()
        self.client.connect(host, port)

    def publish(self, topic, data):

        self.client.publish(
            topic,
            json.dumps(data)
        )