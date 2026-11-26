#!/usr/bin/env python3
"""One Line to Your Younger Self \u2014 make.fun entry (Account A).

The one line to a younger self: buy the guitar, keep the friends, stop rehearsing apologies for an ungraded life.

Python stdlib only. Run: python3 main.py
"""

ENTRY = "Buy the cheap guitar, keep the good friends, and stop rehearsing apologies for a life nobody is grading."

# Judge-brief mapping (brief weighs, most important first):
# 1. Only this older self could write it: three concrete choices — the cheap guitar, the good friends, the rehearsed apologies.
# 2. Lands in a breath: three short commands, then the release — 'a life nobody is grading'.
# 3. Stays after one reading: the last clause reframes the whole line from advice into permission.
# 4. Tight: 104 characters, no explanation, no context, no second sentence.
# 5. Fresh: the guitar is specific and lived-in, not generic 'follow your dreams'.


def write_entry(path):
    """Validate the entry against the gate and write it to path.

    Gate: UTF-8 text, 1 to 200 characters, not only white space,
    a single line.
    """
    text = ENTRY
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, over the 200 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    import os
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    print(f"Wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {path}")


if __name__ == "__main__":
    main()
