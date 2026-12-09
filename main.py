import os

# The bounty takes a single sentence of 1 to 250 characters and at most
# 25 words; fail loudly in the sandbox instead of handing in a line the
# gate would refuse.
MAX_CHARS = 250
MAX_WORDS = 25

ENTRY = 'I once argued with my toaster for ten minutes, lost, and apologized to it — no robot would ever be that embarrassingly human.'

def validate(text):
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} cap")
    if sum(text.count(m) for m in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))

if __name__ == "__main__":
    main()
