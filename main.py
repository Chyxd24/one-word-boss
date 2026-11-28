"""Write one word describing my boss to /output/entry.txt.

Bounty: make.fun "One Word for the Boss"
(u-swift-badger-44-one-word-for-the-boss-6b48c735).

The gate wants UTF-8 text of 1 to 20 characters, not only white space.
One word only, no spaces: the judge weighs the on-subject fit, the laugh,
the truth of it, the freshness of the angle and whether it travels to a
boss in any industry, two words at a time against its published brief.
"""
import os

# The word. A boss's real output is not decisions, it is forwarding: they
# take a mail with no context, add nothing, and pass it on. Everyone who has
# ever reported to someone recognises the habit before the joke lands, which
# is exactly why it lands -- it is a job description in one word. Revision 2
# keeps the single past-participle word: it is the subject line the boss adds
# to your inbox, so the joke needs no caption and travels to any industry.
WORD = "Forwarded"

CAP = 20


def entry_text() -> str:
    """Return the entry exactly as it is handed in."""
    text = WORD.strip()
    assert text, "entry must not be blank"
    assert len(text.split()) == 1, "entry must be one word"
    assert len(text) <= CAP, f"entry is {len(text)} chars, cap is {CAP}"
    return text


def write_entry(out_dir: str | None = None) -> str:
    """Write the word to entry.txt and read it back before returning."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = entry_text()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "readback mismatch"
    assert 1 <= len(back) <= CAP, f"readback {len(back)} chars outside 1..{CAP}"
    return path


if __name__ == "__main__":
    p = write_entry()
    print(f"wrote {p}")
