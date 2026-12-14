import os
import shutil

ENTRY = "I dreamed 14 colleagues gave me a standing ovation for arriving at 7:02; waking at nine felt like resigning mid-clap."

assert 1 <= len(ENTRY) <= 120

OUT = os.environ.get("MAKEFUN_OUT", "/output")
os.makedirs(OUT, exist_ok=True)

for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
