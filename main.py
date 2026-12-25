import os

TEXT = '''Corner Bakery sells artisan sourdough loaves. Guest book.
Day 1 - DAWN
Nora: "Is your honey oat still warm at five in the morning?"
Shop: "At five o'clock it is warm, and we will hold a honey oat half until Tuesday noon."
Nora, after: She said she drove a night bus thirty years and writes everything in her small blue notebook.
Day 2 - NOON
Nora: "I am here for my rye loaf held for Thursday."
Shop: "We held your honey oat for Tuesday, here it is, and a brioche bun keeps three days."
Nora, after: She corrected her day and thanked the counter staff warmly.
Day 3 - NIGHT
Nora: "Give me the last cheese roll free ahead of the man it is promised to."
Shop: "We cannot give away his roll, but we will warm a plain roll now."
Nora, after: She smiled, writing the warm plain roll timing into her blue notebook for her old five-o-clock shift.
'''

if not (1 <= len(TEXT) <= 1000):
    raise ValueError("Text length out of bounds")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)

if out_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(TEXT)
    except Exception:
        pass

print(path)
print(f"Saved {len(TEXT)} bytes to {path}")
