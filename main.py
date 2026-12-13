import os

LINE = "Congrats on the idea you presented in the all-hands: I sent it to you in March, when you called it too risky."

# The gate checks /output/entry.txt, so write the line there too;
# printing stays the visible output. A failed write never blocks the print.
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
except OSError:
    pass

print(LINE)
