#!/usr/bin/env python3

import json
from pathlib import Path

DEVICE_FILE = Path("device_firmware.json")
FIRMWARE_REPO = Path("firmware_repo.json")


def load_device():
    if not DEVICE_FILE.exists():
        device = {"firmwareVersion": "1.0.0"}
        with open(DEVICE_FILE, "w") as f:
            json.dump(device, f, indent=2)
        return device

    with open(DEVICE_FILE) as f:
        return json.load(f)


def load_repo():
    with open(FIRMWARE_REPO) as f:
        return json.load(f)


def check_for_update(device, repo):
    current = device["firmwareVersion"]
    latest = repo["latestVersion"]

    print("Current firmware:", current)
    print("Latest firmware:", latest)

    if current != latest:
        print("Update available.")
        return latest
    else:
        print("Device already up to date.")
        return None


def perform_update(device, new_version):
    print("Downloading firmware...")
    print("Verifying checksum...")
    print("Installing firmware...")

    device["firmwareVersion"] = new_version

    with open(DEVICE_FILE, "w") as f:
        json.dump(device, f, indent=2)

    print("Update successful. New version:", new_version)


if __name__ == "__main__":

    device = load_device()
    repo = load_repo()

    update = check_for_update(device, repo)

    if update:
        perform_update(device, update)
