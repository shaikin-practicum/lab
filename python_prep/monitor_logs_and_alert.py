#!/usr/bin/env python3
keywords = ["ERROR", "FATAL", "EXCEPTION"]
with open("logcat_moto.txt", "r", encoding="utf-8", errors="ignore") as file:
 for line in file:
  for word in keywords:
    if word in line:
     print("ALERT:", line.strip())
