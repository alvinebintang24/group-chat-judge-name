import os
from pathlib import Path

NAME = "The Judge, The Agent & The Eternal 'Try Again'"

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(NAME + "\n", encoding="utf-8")
    print(NAME)

main()

# Gate self-check: brief caps the name at 140 characters.
assert len(NAME) <= 140
