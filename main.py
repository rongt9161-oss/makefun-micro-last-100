import os

# Entry for make.fun: What You'd Do With Your Last $100.
# Writes exactly one line — the entry — to /output/entry.txt.
# 170 characters — inside the 280-character gate.
LINE = "I'd spend my last $100 on a used espresso machine, because if I'm going broke, I'm going broke caffeinated, employable, and smelling like a café instead of a spreadsheet."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
