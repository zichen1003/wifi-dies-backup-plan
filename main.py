#!/usr/bin/env python3
"""Wi-Fi Dies Backup Plan — make.fun one-sentence comedy entry.

Writes one funny sentence (at most 240 characters) giving a plan for
when the Wi-Fi dies completely to /output/entry.txt, with no trailing
newline, and prints it. Deterministic, standard library only.
"""

import os
import stat
import tempfile

# Candidate shortlist, first draft:
# 1. Fridge light as the only screen still working.
# 2. Family gathered round the router like cavemen round a fire,
#    chanting "off, wait ten seconds, on again".
# 3. Rationing phone battery like wartime chocolate.
# 4. Meeting the people who live in my house, then staring at the
#    router like a campfire that owes us money.
# 5. Describing remembered memes like elders passing down folklore.
# Draft 1 merged 1 and 5 but ran 203 chars with a soft ending.
# Draft 2 named the backup plan outright and ended on cave
# paintings, but the metaphor floated loose. Draft 3 tied it down
# (fridge as campfire, family as cavemen, memes as cave paintings)
# yet ran 222 chars. Final draft 4 trims every spare word: the
# brief rewards crisp wording and gives length no credit. Naming
# the "backup plan" keeps it plainly on subject, and describing a
# meme aloud is the inherently funny action the joke lands on.
LINE = (
    "When the Wi-Fi dies, my backup plan is to gather everyone "
    "around the open fridge like cavemen round a fire — the last "
    "glowing screen left — and describe our memes from memory "
    "like cave paintings."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def _write_atomic(path: str, text: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, must be 1-240"
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    try:
        _write_atomic(OUTPUT_PATH, LINE)
    except OSError:
        _write_atomic(FALLBACK_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
