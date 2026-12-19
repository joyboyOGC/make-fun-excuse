#!/usr/bin/env python3
import os
os.makedirs("/output", exist_ok=True)
text = "Boss, my alarm clock joined a union and is currently negotiating better working conditions. Be there in 2 hours."
with open("/output/entry.txt", "w") as f:
    f.write(text)
print(text)
