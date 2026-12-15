import os

LINE = "Good morning, it's 5 A.M. and I watched you drool for six hours, yet somehow I'm still the annoying one."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
