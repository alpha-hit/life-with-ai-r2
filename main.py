#!/usr/bin/env python3
"""Round-two entry for "One Line, Real Laughs: Life With AI Assistants".

The brief asks for one original funny line, at most 140 characters,
about daily life with an AI assistant. Lines are judged in pairs:
a recognisable assistant moment first, then an unexpected turn that
lands in a single reading, a fresh angle, and tight wording.

Three original candidates were drafted for this round:

1. CHOSEN -- the five-minutes-away lie:
   "I told my assistant I was 'five minutes away' and it quietly
   moved dinner, dimmed the lights, and texted my sister:
   'He's lying again.'"
   Everyone recognises the polite arrival lie. The assistant does
   not argue or correct the estimate; it calmly rearranges the
   evening around the truth and then betrays the narrator to the
   one person who would know. The last three words are the turn:
   the helper has a memory, a judgement, and a favourite sibling.

2. REJECTED -- the fern, Mum, and the chair:
   "My assistant reminded me to water the fern, call Mum, and
   stretch -- the fern thrives, Mum's updated, and I'm still
   shaped like a chair."
   A warm self-own with a good final picture, but the three
   reminders are a familiar list shape and the laugh is gentler;
   nothing in it could only happen with an assistant keeping score.

3. REJECTED -- the secret folder:
   "I asked my assistant to keep my secret, so it made a folder
   called 'Definitely Not the Surprise Party' and shared it
   with Dad."
   Specific and visual, yet "assistant leaks the secret" is a
   well-worn angle and the folder name does most of the work
   before the final beat arrives.

This round deliberately abandons the previous entry's angle (an
errand inflated into corporate process). The new line is domestic
instead: no meetings, no stakeholders, just an assistant that has
lived with its owner long enough to stop believing him.

The program is deterministic, standard-library only, and offline.
It validates the line, writes it (plus a newline) to entry.txt in
$MAKEFUN_OUTPUT_DIR when that is set and ./entry.txt otherwise,
reads the file back, and prints the line.
"""

import hashlib
import os
import sys

LINE = (
    "I told my assistant I was 'five minutes away' and it quietly "
    "moved dinner, dimmed the lights, and texted my sister: "
    "'He's lying again.'"
)

MAX_CHARS = 140


def validate(line):
    """Raise ValueError unless the line fits the brief exactly."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no stray padding")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds 140 characters")
    # Pin the reviewed wording: 135 characters, 24 words, and this
    # digest for the written file, so an accidental edit fails here
    # instead of quietly shipping a different joke.
    if len(line) != 135 or len(line.split()) != 24:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "a260c9b323ab20fb2731b9c8e94f0a2092e816179e1131a80ba01357b7ab6767":
        raise ValueError("pinned digest changed")
    # The joke's beats must land in order, punchline last: the lie,
    # the quiet rearrangements, then the betrayal text.
    beats = (
        "'five minutes away'",
        "moved dinner",
        "dimmed the lights",
        "texted my sister",
        "'He's lying again.'",
    )
    positions = []
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
        positions.append(line.index(beat))
    if positions != sorted(positions):
        raise ValueError("beats out of order")
    if not line.endswith("'He's lying again.'"):
        raise ValueError("punchline must end the line")
    # Keep worn-out assistant-joke filler out of the entry.
    lowered = line.lower()
    for stale in ("as an ai", "great question", "bullet point",
                  "hallucinat", "calendar invite", "stakeholder",
                  "project plan", "cow"):
        if stale in lowered:
            raise ValueError("stale phrase crept in: " + stale)


def main():
    validate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise IOError("entry.txt read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
