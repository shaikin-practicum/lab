#!/usr/bin/env python3

import json
from pathlib import Path

FIRMWARE_REPO = Path("firmware_repo.json")

def get_latest_firmware():
    if not FIRMWARE_REPO.exists():
        print("Firmware repository not found.")
        return None

    with open(FIRMWARE_REPO) as f:
        repo = json.load(f)

    return repo["latestVersion"]

if __name__ == "__main__":
    latest = get_latest_firmware()

    if latest:
        print("Latest firmware version:", latest)
