import os

TEXT = "You've flipped me six times tonight hunting the cool side; spoiler: you are the heat source."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
