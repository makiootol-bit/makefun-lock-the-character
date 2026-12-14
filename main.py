#!/usr/bin/env python3
"""Bounty entry: "Lock the Character, Lock the Look" (make.fun).

The deliverable is a single reusable AI-video formula that keeps one
original animated character -- Kiko, a mint robot cat -- recognisable in
every shot of a short story, with a stable voice and a clean finish.
This program writes that formula, unchanged, to the entry file.

Design notes
------------
* The formula is a plain constant: no clock, no randomness, no network,
  no environment lookups. Any number of runs therefore produce
  byte-identical output, as the bounty requires.
* The text is stored as a list of lines so each of the six required
  blocks (reference sheet, shot template, continuity, sound, quality
  control, troubleshooting) stays readable and editable on its own,
  preceded by one identity line that anchors the character.
* Two destinations are attempted: the grader path /output/entry.txt
  first, then ./output/entry.txt under the working directory so a
  local checkout can verify the result by hashing it.
"""

import os

# One line per block. Line 0 names the character; lines 1-6 are the
# six blocks the brief asks for, written tersely because the whole
# formula must fit in 1,000 UTF-8 characters.
FORMULA_LINES = [
    "KIKO FORMULA: robot cat, matte mint shell, amber round eyes, red scarf, "
    "left-ear rivet, stubby legs, 2.5-head body.",
    '1) REF: front/profile/back, 6 poses+6 expressions, plain bg. Fixed anchor: '
    '"Kiko, mint robot cat, amber eyes, red scarf, ear rivet". '
    "Palette #A8D8C8/#F2A541/#D64541.",
    "2) SHOT: [anchor]+[one action]+[place]+[wide/medium/close]+[28/35/50mm]"
    "+[5600K key light]+[flat cel]. Negative: human,fur,extra limbs,logo,deformed eyes.",
    "3) CONTINUITY: seed 777; ref imgs every shot 0.7-0.85; LoRA/adapter 0.8; "
    "scarf always on; prop/bg bible IDs (BG01 kitchen); end-frame=next start-frame.",
    "4) SOUND: childlike synth, formant+15%, ≤160wpm; dialogue 2.5 words/sec; "
    "mouth shapes A/E/I/O/U; ambience -26dB, music -20dB sidechained, SFX on contact frames.",
    "5) QC: gen 720p→upscale 1440p, interpolate 24fps, anti-flicker, inspect eyes/hands; "
    "export 1080x1920 H.264 16Mbps, -14 LUFS.",
    "6) FIX: drift→raise ref; color shift→add hex; flicker→lower motion; "
    "lip off→±100ms; blur→re-upscale.",
]

ENTRY_TEXT = "\n".join(FORMULA_LINES)

# Brief gate: the formula must be 1-1,000 UTF-8 characters. A few
# symbols in the text (≤, →) are multi-byte, so the check measures the
# encoded form rather than the plain string length.
MIN_CHARS = 1
MAX_CHARS = 1000


def check_length(text):
    """Fail fast if *text* falls outside the brief's length gate.

    Also asserts the seven-line structure (identity line plus the six
    required blocks) so an accidental edit that drops a block fails
    loudly before anything is written.
    """
    size = len(text.encode("utf-8"))
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise SystemExit(
            f"entry is {size} UTF-8 chars, outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    assert len(text.splitlines()) == 7, "entry must keep 7 lines (identity + 6 blocks)"
    return size


def output_targets():
    """Entry-file paths to try, grader location first."""
    return [
        "/output/entry.txt",
        os.path.join(os.getcwd(), "output", "entry.txt"),
    ]


def emit(text):
    """Write *text* plus one trailing newline to every writable target.

    Returns the paths actually written. Raises SystemExit when none of
    the targets could be written, so a broken run fails loudly instead
    of silently leaving no entry behind.
    """
    payload = text + "\n"
    done = []
    for path in output_targets():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(payload)
        except OSError:
            continue
        done.append(path)
    if not done:
        raise SystemExit("could not write entry.txt to any output path")
    return done


def main():
    check_length(ENTRY_TEXT)
    for path in emit(ENTRY_TEXT):
        print(path)


if __name__ == "__main__":
    main()
