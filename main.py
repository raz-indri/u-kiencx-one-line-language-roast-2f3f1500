import os

LINE = "One typo in a C++ template produces an error message longer than the novel you've been procrastinating on."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
