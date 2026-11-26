#!/usr/bin/env python3
"""Write the one word grandma would text about AI to /output/entry.txt.

The word is "Robut": the typo of "robot" she would actually type.
"""

import os

WORD = "Robut"

# The bounty gates the word at 1-30 characters.
if not 1 <= len(WORD) <= 30:
    raise SystemExit("word must be 1-30 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(WORD)
