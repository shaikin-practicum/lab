#!/usr/bin/env python3

import json
import re
from datetime import datetime, UTC
from pathlib import Path
import uuid

REGISTRY_FILE = Path("device_registry.json")

SERIAL_PATTERN = r"^[A-Z]{2}-\d{6}$"


def is_valid_serial(serial_number):
    return re.fullmatch(SERIAL_PATTERN, serial_number) is not None


def provision_device(serial_number):
    # 🔹 Format validation first
    if not is_valid_serial(serial_number):
        print("Invalid serial number format.")
        print("Expected format: LL-123456 (Two capital letters, hyphen, six digits)")
        return

    if not REGISTRY_FILE.exists():
        print("No registry found.")
        return

    with open(REGISTRY_FILE, "r") as f:
        registry = json.load(f)

    for device in registry:
        if device["serialNumber"] == serial_number:
            if device["provisioned"]:
                print("Device already provisioned.")
                return

            device["cloudId"] = f"CLOUD-{uuid.uuid4()}"
            device["provisioned"] = True
            device["provisionedAt"] = datetime.now(UTC).isoformat()

            with open(REGISTRY_FILE, "w") as f:
                json.dump(registry, f, indent=2)

            print("Provisioning successful.")
            print(json.dumps(device, indent=2))
            return

    print("Device not found.")


if __name__ == "__main__":
    serial = input("Enter serial number to provision: ").strip()
    provision_device(serial)
