import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)

# One emoji for the wallet today: a headstone. RIP — the wallet is dead,
# zero, gone. Every trader reads "RIP" instantly, no explanation needed.
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write("\U0001faa6")
