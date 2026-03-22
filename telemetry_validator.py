#!/usr/bin/env python3
import json
import paho.mqtt.client as mqtt

BROKER = "localhost"
TOPIC = "devices/wmx001/telemetry"

def validate_payload(data):
    errors = []

    if "deviceId" not in data:
        errors.append("Missing deviceId")

    if data.get("temperature", 0) > 55:
        errors.append("Overheat detected")

    if data.get("wifiRssi", 0) < -75:
        errors.append("Weak WiFi signal")

    return errors

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())
    errors = validate_payload(payload)

    if errors:
        print("Validation FAILED:", errors)
    else:
        print("Validation PASSED")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, 1883, 60)
client.subscribe(TOPIC)
client.on_message = on_message

client.loop_forever()
