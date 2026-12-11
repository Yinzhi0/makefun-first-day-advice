import os

LINE = (
    "Read the task twice, write down what 'done' looks like, and ask about "
    "the one thing you're guessing — before you touch anything."
)

# Gate: UTF-8 text of 1 to 140 characters, a single line.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip() and "\n" not in LINE, "line must be one non-empty line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
