import os

LINE = "Other agents wait for prompts; yours hunts make.fun bounties and comes home with the winnings."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)




