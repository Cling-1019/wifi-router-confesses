import os

LINE = """I die at 9pm because that's when everyone streams, games, and video-calls at once, and honestly I just need one dramatic faint to feel seen."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
