import os

ENTRY = "v2.0 known issue (won't fix): mosquitoes. 4.2 billion duplicate reports filed since v1.0, all closed as 'working as intended, see food chain.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
