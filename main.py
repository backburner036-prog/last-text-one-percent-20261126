"""Last Text at One Percent — make.fun bounty entry.

Writes the dying phone's final text to /output/entry.txt.
The text is assembled from its three beats so each beat can be
checked on its own before the whole message is written out.
"""

import os

# Beat 1: the farewell — the phone says goodbye to its charger.
BEAT_FAREWELL = "tell my charger I loved it."

# Beat 2: the twist — the phone takes something with it.
BEAT_SABOTAGE = "also I ate your alarm."

# Beat 3: the stakes — the owner is left to face the morning.
BEAT_STAKES = "good luck waking up, I am going dark now"


def build_text():
    """Join the three beats into the single final text."""
    beats = [BEAT_FAREWELL, BEAT_SABOTAGE, BEAT_STAKES]
    return " ".join(beats)


def main():
    text = build_text()
    # Measured length is 91 chars — well under the 200-char cap.
    # Gate: the bounty requires 1-200 characters, non-blank.
    assert 1 <= len(text) <= 200, f"text is {len(text)} chars, must be 1-200"
    assert text.strip(), "text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what we wrote must read back byte-identical.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text, "round-trip mismatch"
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
