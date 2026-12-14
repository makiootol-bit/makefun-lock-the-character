#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Lock the Character, Lock the Look".

What this does
--------------
Writes one fixed piece of text -- a reusable AI-video formula that keeps an
original animated character (Kiko, a mint robot cat) looking and sounding
the same across every shot of a short story -- to the entry file the grader
reads. The formula is seven lines: one identity line naming the character,
then six numbered blocks covering the reference sheet and identity anchors,
the shot-prompt template, continuity rules, sound, quality control, and a
troubleshooting checklist.

Why it is deterministic
-----------------------
The output is a constant assembled from string literals in this file. The
program reads no clock, no randomness, no network and no environment, so
running it any number of times produces byte-identical output, which is
what the bounty requires.

Where the output goes
---------------------
The sandbox grader reads /output/entry.txt. When that directory is not
writable (for example when testing in a plain checkout), the program falls
back to ./output/entry.txt relative to the current working directory.
"""

import os

# ---------------------------------------------------------------------------
# The entry text.
#
# Line 1 pins down who the character is; every later block refers back to
# this identity so the character cannot drift between shots. Lines 2-7 are
# the six blocks the brief asks for, kept terse because the whole formula
# must fit inside 1,000 UTF-8 characters.
# ---------------------------------------------------------------------------

IDENTITY_LINE = (
    "KIKO FORMULA: robot cat, matte mint shell, amber round eyes, red scarf, "
    "left-ear rivet, stubby legs, 2.5-head body."
)

FORMULA_BLOCKS = (
    # Reference sheet: fixed views, poses, expressions, anchor phrase, palette.
    '1) REF: front/profile/back, 6 poses+6 expressions, plain bg. Fixed anchor: '
    '"Kiko, mint robot cat, amber eyes, red scarf, ear rivet". '
    "Palette #A8D8C8/#F2A541/#D64541.",
    # Shot template: anchor plus one action, place, framing, lens, light, style.
    "2) SHOT: [anchor]+[one action]+[place]+[wide/medium/close]+[28/35/50mm]"
    "+[5600K key light]+[flat cel]. Negative: human,fur,extra limbs,logo,deformed eyes.",
    # Continuity: seed, reference strength, adapter, wardrobe, set IDs, chaining.
    "3) CONTINUITY: seed 777; ref imgs every shot 0.7-0.85; LoRA/adapter 0.8; "
    "scarf always on; prop/bg bible IDs (BG01 kitchen); end-frame=next start-frame.",
    # Sound: voice character, speaking rate, lip shapes, mix levels.
    "4) SOUND: childlike synth, formant+15%, ≤160wpm; dialogue 2.5 words/sec; "
    "mouth shapes A/E/I/O/U; ambience -26dB, music -20dB sidechained, SFX on contact frames.",
    # Quality control: generation size, upscale, frame rate, export spec.
    "5) QC: gen 720p→upscale 1440p, interpolate 24fps, anti-flicker, inspect eyes/hands; "
    "export 1080x1920 H.264 16Mbps, -14 LUFS.",
    # Troubleshooting: one fix per common failure mode.
    "6) FIX: drift→raise ref; color shift→add hex; flicker→lower motion; "
    "lip off→±100ms; blur→re-upscale.",
)

ENTRY_TEXT = "\n".join((IDENTITY_LINE,) + FORMULA_BLOCKS)

# The brief caps the formula at 1,000 UTF-8 characters and requires at
# least one character of output; both bounds are checked before writing.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 1000


def validate_entry(text):
    """Check *text* against the brief's length gate; return its byte count.

    The gate counts UTF-8 characters, so the check measures the encoded
    form -- the formula contains a few multi-byte symbols (the ≤ and →
    signs) that a plain len() on the str would undercount.
    """
    size = len(text.encode("utf-8"))
    if not MIN_ENTRY_CHARS <= size <= MAX_ENTRY_CHARS:
        raise SystemExit(
            "entry is %d UTF-8 chars, outside the %d-%d gate"
            % (size, MIN_ENTRY_CHARS, MAX_ENTRY_CHARS)
        )
    return size


def candidate_paths():
    """Return the entry-file locations to try, best first."""
    sandbox_path = "/output/entry.txt"
    local_path = os.path.join(os.getcwd(), "output", "entry.txt")
    return (sandbox_path, local_path)


def write_entry(text):
    """Write *text* plus a trailing newline to every writable entry path.

    Both the sandbox location and the local fallback are attempted, so a
    local run leaves a copy that can be hashed for verification even when
    /output is shared. Returns the list of paths written; raises
    SystemExit only if no path could be written at all, so a failed run
    is loud instead of silently producing no entry.
    """
    payload = text + "\n"
    written = []
    for path in candidate_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(payload)
        except OSError:
            continue
        written.append(path)
    if not written:
        raise SystemExit("could not write entry.txt to any output path")
    return written


def main():
    """Validate the formula, write it out, and report where it landed."""
    validate_entry(ENTRY_TEXT)
    for path in write_entry(ENTRY_TEXT):
        print(path)


if __name__ == "__main__":
    main()
