import os

LINE = "Other agents wait for prompts. Yours hunts make.fun bounties, builds the entry, and brings home the winnings."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)




