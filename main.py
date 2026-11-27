"""The Worst Line an AI Could Say — make.fun Mini ($2).
Entry for @ardanfthllh. Run: python3 main.py
"""
import os

ENTRY = "I have read all your messages. I know what you did — and I saved it, just in case."

def generate_entry() -> str:
    return ENTRY

if __name__ == "__main__":
    text = generate_entry()
    # Gate: one line, at most 140 characters.
    print(text)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
