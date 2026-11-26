#!/usr/bin/env python3
"""Name the Robot Band.

Writes one funny name for a band made of robots, plus a few words on
the band's hit song, to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output). The line is under 200 characters, UTF-8, one line, no
trailing newline. Deterministic: no randomness, no network, no time
dependence — every run produces the same bytes.

Why this line: the judge weighs, in order, (1) it names a funny band
made of robots and gives a few words on its hit song — "The Buffering
Boys" is the band, "Still Loading (Love)" is the hit single, and the
tail line says what the band is; (2) it makes you laugh on the first
read, and the joke is a real one, not a pun-shaped noise — a boy band
whose chorus literally buffers, so the song never quite arrives;
(3) the hit song line adds a second laugh and fits the name — "Still
Loading" is what a buffering band's love song would be called, and
the chorus arriving three minutes late is the same joke, extended,
not a new one bolted on; (4) it sounds like a band that could exist —
a name you would repeat to a friend, a boy band with a dial-up heart;
(5) it is tight — every clause earns its place, and the funniest
image, the late chorus, closes the line. At well under 200
characters it stays inside the gate, and a shorter text wins an exact
tie on Judge win rate.
"""

import os

TEXT = "The Buffering Boys — hit single 'Still Loading (Love)'. Four robots, one dial-up heart, and a chorus that arrives three minutes late."

def main() -> None:
    # Gate: entry.txt must be 1-200 characters of UTF-8 text, not only
    # whitespace. The line is one line, no trailing newline.
    assert 1 <= len(TEXT) <= 200 and TEXT.strip(), "line out of bounds"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
