import os
line = "My AI hallucinates, I fact-check it, and we call that teamwork so neither of us admits who's actually in charge."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
