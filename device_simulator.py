#!/usr/bin/env python3
import json
import time
import random
import paho.mqtt.client as mqtt
from datetime import datetime, UTC

BROKER = "localhost"
TOPIC = "devices/wmx001/telemetry"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, 1883, 60)

def generate_payload():
    return {
        "deviceId": "WMX-001",
        "firmwareVersion": "1.0.0",
        "temperature": round(random.uniform(35, 60), 2),
        "wifiRssi": random.randint(-80, -40),
        "uptimeSeconds": random.randint(1000, 20000),
        "timestamp": datetime.now(UTC).isoformat()
    }

while True:
    payload = generate_payload()
    client.publish(TOPIC, json.dumps(payload))
    print("Published:", payload)
    time.sleep(5)
