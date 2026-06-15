import json
import paho.mqtt.client as mqtt

import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from database.db import get_connection


conn = get_connection()
cursor = conn.cursor()


def on_message(client, userdata, msg):

    print("MESSAGE RECEIVED")

    data = json.loads(msg.payload.decode())

    print(data)

    try:

        cursor.execute(
            """
            INSERT INTO traffic_data
            (
                event_time,
                sensor_id,
                vehicle_count,
                avg_speed
            )
            VALUES
            (
                NOW(),
                %s,
                %s,
                %s
            )
            """,
            (
                data["sensor_id"],
                data["payload"]["vehicle_count"],
                data["payload"]["avg_speed"]
            )
        )

        conn.commit()

        print("INSERTED")

    except Exception as e:

        conn.rollback()   # IMPORTANT
        print("REAL ERROR:")
        print(e)


client = mqtt.Client()

client.on_message = on_message

client.connect(
    "localhost",
    1883
)

client.subscribe(
    "city/traffic"
)

client.loop_forever()