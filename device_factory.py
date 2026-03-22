#!/usr/bin/env python3

import uuid
import random
import json
from datetime import datetime, UTC
from pathlib import Path

REGISTRY_FILE = Path("device_registry.json")


def generate_serial():
    return f"SN-{random.randint(100000, 999999)}"


def generate_mac():
    return "02:%02x:%02x:%02x:%02x:%02x" % tuple(
        random.randint(0, 255) for _ in range(5)
    )


def create_device():
    device = {
        "serialNumber": generate_serial(),
        "deviceId": str(uuid.uuid4()),
        "macAddress": generate_mac(),
        "deviceSecret": str(uuid.uuid4()),
        "provisioned": False,
        "createdAt": datetime.now(UTC).isoformat()
    }
    return device


def save_device(device):
    registry = []

    if REGISTRY_FILE.exists():
        with open(REGISTRY_FILE, "r") as f:
            registry = json.load(f)

    registry.append(device)

    with open(REGISTRY_FILE, "w") as f:
        json.dump(registry, f, indent=2)


if __name__ == "__main__":
    device = create_device()
    save_device(device)
    print("Device created:")
    print(json.dumps(device, indent=2))
