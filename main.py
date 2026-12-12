import os

LINE = "Restart to finish updating: 4 minutes, your open work restored as-is, and no surprise second restart."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
