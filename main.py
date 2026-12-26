#!/usr/bin/env python3
"""Battery at 12 Percent one-line excuse entry."""
import os

ENTRY = "At 12% I'm not dying—this is my emergency fund, and your flashlight and 47 open tabs aren't emergencies."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    data = open("/output/entry.txt", "rb").read()
    assert data == ENTRY.encode()
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY

if __name__ == "__main__":
    main()
