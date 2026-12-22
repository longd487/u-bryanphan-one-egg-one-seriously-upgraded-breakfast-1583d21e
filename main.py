import os

TEXT = (
    "Fry one egg in a spoonful of chili crisp till edges lace crisp and "
    "golden, yolk molten; spoon sizzling chili oil over top. Two minutes, "
    "one jar: crunch, heat, runny-yolk sauce."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
