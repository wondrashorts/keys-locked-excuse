import os
line = "In our defense, you jangle us at two in the morning like a tambourine, so tonight we chose the sofa cushions and silence."
out = "/output" if os.path.isdir("/output") else "/tmp/keys-out"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
