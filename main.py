"""Famous Last Words Before Prod Breaks.

Writes the entry's one line to /output/entry.txt.
Deterministic: the same fixed line on every run, stdlib only.
"""

LINE = "I deleted the failing tests so the build would pass - deploying to prod now."


def main() -> None:
    import os

    # Gate guard: the sealed scorer refuses anything outside 1-140 chars,
    # so fail loudly here instead of writing an entry that can never be judged.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-140")
    if LINE.strip() != LINE or not LINE.strip():
        raise ValueError("line must not be blank or padded with whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back: the two grading runs must produce the same bytes, so prove
    # the file on disk is exactly the line before the run ends.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
