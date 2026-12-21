#!/usr/bin/env python3
"""Builds server/roster/hostelA-roster.csv: two demo students per room, rooms 101-858 (floors 1-8, rooms 01-58).
Every student is fake (student101a@thapar.edu and so on). Room 224 also holds the one administrator, so there are 928 accounts.
Columns: name,email,roll_number,room,password_hash (then run tools/make_credentials.js to set passwords)."""
import csv, os
ADMIN = ("Ananya Singh", "ananyasingh1852004@gmail.com", 224)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "server", "roster", "hostelA-roster.csv")
rows = []
for floor in range(1, 9):
    for n in range(1, 59):
        room = floor * 100 + n
        for s in "ab":
            rows.append([f"Demo Student {room}{s.upper()}", f"student{room}{s}@thapar.edu", "", room, ""])
i = next(k for k, r in enumerate(rows) if r[3] == ADMIN[2] and r[1].startswith(f"student{ADMIN[2]}b"))
rows[i] = [ADMIN[0], ADMIN[1], "", ADMIN[2], ""]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["name", "email", "roll_number", "room", "password_hash"]); w.writerows(rows)
print(len(rows), "accounts written")
