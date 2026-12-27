"""Coffee machine's Monday excuse, one line to /output/entry.txt."""

import os

line = "I've ground 214 beans since 6:02 for six 'quick ones'—yours is drip speed while the last 18g finish their exit interview."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
