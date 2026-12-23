#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the chosen Wi-Fi speed word + note to /output/entry.txt.

Entry for make.fun "One Word for Your Wi-Fi Speed Right Now"
(u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c).
Gate: /output/entry.txt is UTF-8 text of 1 to 180 characters,
not only white space. Brief: one word, then a punchy note of at
most eight words and at most 100 characters, in English.
Judge criteria in order: (1) one word + brief note on subject,
(2) instant laugh, (3) vivid imagery, (4) economy of words,
(5) clean, broadly shareable humour.

Chosen (50 chars; note 6 words, 41 chars):
"Ghosted. Full bars, router online, internet isn't."
Angle: the field is saturated with slow metaphors (glacial,
molasses, pigeon post, prehistoric, tectonic), so this takes
the other universal scene — full bars, router happily online,
zero internet — in one modern word everyone gets instantly,
with the punch ("isn't") in the last word. Revised at submit
time to put the full-bars image in the note itself.

Runner-up (43 chars):
"Dial-up. Even my loading bar needs loading."
Meta recursion is funny, but "dial-up" is a modal slow premise
and the image is less specific than the ghosted router.
"""

import hashlib
import os
import stat

LINE = "Ghosted. Full bars, router online, internet isn't."
NOTE = "Full bars, router online, internet isn't."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert len(NOTE) <= 100, "note must be at most 100 characters"
    assert len(NOTE.split()) <= 8, "note must be at most eight words"
    assert text == "Ghosted. " + NOTE, "one word, then the note"
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    assert mode == 0o644, "entry.txt must be mode 0644"
    with open(OUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "read-back bytes differ from written bytes"
    decoded = back.decode("utf-8")
    assert decoded == text, "read-back text differs from chosen line"
    print(len(text), "chars,", len(data), "bytes")
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("entry:", decoded)


if __name__ == "__main__":
    main()
