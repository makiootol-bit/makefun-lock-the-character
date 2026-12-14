#!/usr/bin/env python3
"""Make.fun entry: Lock the Character, Lock the Look.

One reusable AI video formula (gate: 1-1,000 UTF-8 characters) that keeps an
original animated character -- Kiko, a mint robot cat -- recognizable across
scenes, shots, expressions and poses, with one steady voice and a polished
finish. The six numbered blocks mirror the brief: reference sheet and identity
anchors, shot prompt template, continuity rules, sound, quality control, and
a troubleshooting checklist.

Deterministic by construction: the text below is fixed, with no random, no
clock, no network and no environment input, so two runs write identical
bytes. The grader reads /output/entry.txt; a local ./output/entry.txt is the
fallback for testing outside the sandbox.
"""
import os

# Identity line: the character every later block locks onto.
CHARACTER = (
    "KIKO FORMULA: robot cat, matte mint shell, amber round eyes, red scarf, "
    "left-ear rivet, stubby legs, 2.5-head body."
)

# The six formula blocks, in brief order.
BLOCKS = [
    # 1) Reference sheet + fixed identity anchor + palette.
    '1) REF: front/profile/back, 6 poses+6 expressions, plain bg. Fixed anchor: '
    '"Kiko, mint robot cat, amber eyes, red scarf, ear rivet". '
    "Palette #A8D8C8/#F2A541/#D64541.",
    # 2) Shot prompt template with slots + negative prompt.
    "2) SHOT: [anchor]+[one action]+[place]+[wide/medium/close]+[28/35/50mm]"
    "+[5600K key light]+[flat cel]. Negative: human,fur,extra limbs,logo,deformed eyes.",
    # 3) Continuity: seed, reference weight, adapter, wardrobe, bible IDs, transitions.
    "3) CONTINUITY: seed 777; ref imgs every shot 0.7-0.85; LoRA/adapter 0.8; "
    "scarf always on; prop/bg bible IDs (BG01 kitchen); end-frame=next start-frame.",
    # 4) Sound: voice profile, dialogue timing, lip-sync, ambience/music/SFX levels.
    "4) SOUND: childlike synth, formant+15%, ≤160wpm; dialogue 2.5 words/sec; "
    "mouth shapes A/E/I/O/U; ambience -26dB, music -20dB sidechained, SFX on contact frames.",
    # 5) Quality control: upscale, interpolation, artifact checks, export settings.
    "5) QC: gen 720p→upscale 1440p, interpolate 24fps, anti-flicker, inspect eyes/hands; "
    "export 1080x1920 H.264 16Mbps, -14 LUFS.",
    # 6) Troubleshooting checklist: symptom -> fix.
    "6) FIX: drift→raise ref; color shift→add hex; flicker→lower motion; "
    "lip off→±100ms; blur→re-upscale.",
]

FORMULA = "\n".join([CHARACTER, *BLOCKS])

# Brief gate: the entry must be 1-1,000 UTF-8 characters.
MIN_CHARS = 1
MAX_CHARS = 1000


def check_length(text):
    """Fail fast if the entry falls outside the 1-1,000 character gate."""
    count = len(text.encode("utf-8"))
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise SystemExit(
            "entry is %d UTF-8 chars, outside gate %d-%d" % (count, MIN_CHARS, MAX_CHARS)
        )
    return count


def output_candidates():
    """Entry paths in priority order: sandbox /output, then local ./output."""
    return ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]


def write_entry(text):
    """Write text to the first writable entry path; return that path."""
    for path in output_candidates():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text + "\n")
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output path")


def main():
    check_length(FORMULA)
    print(write_entry(FORMULA))


if __name__ == "__main__":
    main()
