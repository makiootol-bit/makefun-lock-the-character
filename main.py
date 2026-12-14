"""Kiko character-lock formula entry builder.

Why this wording works
----------------------
The entry treats character consistency like an engineering spec instead of a
vague wish. A robot cat is already a memorable silhouette, but the joke and
the usefulness come from how stubbornly specific the anchors are: matte mint
shell, amber round eyes, red scarf, and one rivet on the left ear. Those four
details survive almost any generator drift because each one is checkable at a
glance -- colour, eye shape, accessory, and an asymmetric marker that makes
mirroring mistakes obvious.

The 2.5-head body ratio matters for the same reason. It is a proportion a
model can actually follow, unlike "cute proportions", and stubby legs keep the
silhouette from quietly stretching into a generic mascot. The fixed anchor
phrase is repeated verbatim in every shot prompt so the text encoder sees the
same identity tokens in the same order, while only action, place, framing,
lens, and light are allowed to change around it.

Each numbered block locks one failure mode:
  1) REF        -- reference sheet and palette, so identity has a source.
  2) SHOT       -- prompt grammar plus negatives, so shots stay comparable.
  3) CONTINUITY -- seed, reference weight, and frame chaining between cuts.
  4) SOUND      -- voice and mix numbers, so audio identity matches visual.
  5) QC         -- upscale, frame rate, and loudness targets for delivery.
  6) FIX        -- a troubleshooting table mapping symptom to one knob.

The humour is dry: a tiny robot cat gets the production discipline of a
franchise film, complete with a prop bible and sidechained music. Nothing in
the entry explains that joke; the over-engineering is the joke, and it also
happens to be genuinely usable advice.
"""

from pathlib import Path

# The entry text is assembled from named blocks so each lock can be reviewed
# on its own. Joining with single newlines and one trailing newline keeps the
# output byte-stable across runs and platforms.
HEADER = (
    "KIKO FORMULA: robot cat, matte mint shell, amber round eyes, red scarf, "
    "left-ear rivet, stubby legs, 2.5-head body."
)

REFERENCE_BLOCK = (
    '1) REF: front/profile/back, 6 poses+6 expressions, plain bg. '
    'Fixed anchor: "Kiko, mint robot cat, amber eyes, red scarf, ear rivet". '
    "Palette #A8D8C8/#F2A541/#D64541."
)

SHOT_BLOCK = (
    "2) SHOT: [anchor]+[one action]+[place]+[wide/medium/close]"
    "+[28/35/50mm]+[5600K key light]+[flat cel]. "
    "Negative: human,fur,extra limbs,logo,deformed eyes."
)

CONTINUITY_BLOCK = (
    "3) CONTINUITY: seed 777; ref imgs every shot 0.7-0.85; LoRA/adapter 0.8; "
    "scarf always on; prop/bg bible IDs (BG01 kitchen); "
    "end-frame=next start-frame."
)

SOUND_BLOCK = (
    "4) SOUND: childlike synth, formant+15%, \u2264160wpm; dialogue 2.5 words/sec; "
    "mouth shapes A/E/I/O/U; ambience -26dB, music -20dB sidechained, "
    "SFX on contact frames."
)

QC_BLOCK = (
    "5) QC: gen 720p\u2192upscale 1440p, interpolate 24fps, anti-flicker, "
    "inspect eyes/hands; export 1080x1920 H.264 16Mbps, -14 LUFS."
)

FIX_BLOCK = (
    "6) FIX: drift\u2192raise ref; color shift\u2192add hex; flicker\u2192lower motion; "
    "lip off\u2192\u00b1100ms; blur\u2192re-upscale."
)

ENTRY_BLOCKS = [
    HEADER,
    REFERENCE_BLOCK,
    SHOT_BLOCK,
    CONTINUITY_BLOCK,
    SOUND_BLOCK,
    QC_BLOCK,
    FIX_BLOCK,
]

# Identity anchors that must survive any future edit of the blocks above.
REQUIRED_ANCHORS = [
    "Kiko",
    "mint",
    "amber",
    "red scarf",
    "ear rivet",
    "#A8D8C8",
    "seed 777",
]


def build_entry_text(blocks):
    """Join the blocks into the final entry with exactly one trailing newline."""
    cleaned = [block.strip() for block in blocks]
    return "\n".join(cleaned) + "\n"


def validate_entry(text):
    """Check the structural promises the formula makes to a reader.

    A valid entry keeps every identity anchor, numbers its six locks in
    order, and stays compact enough to paste into a prompt or a README.
    Beyond presence, the locks must appear in ascending order (a reader
    follows them as a pipeline), no line may carry trailing whitespace
    (invisible drift that breaks prompt diffs), blank lines are banned so
    the block count stays exactly seven, and the palette must keep all
    three hex swatches because colour is half of Kiko's identity.
    """
    problems = []
    for anchor in REQUIRED_ANCHORS:
        if anchor not in text:
            problems.append(f"missing anchor: {anchor}")
    positions = []
    for step in range(1, 7):
        marker = f"{step})"
        index = text.find(marker)
        if index == -1:
            problems.append(f"missing numbered lock: {marker}")
        positions.append(index)
    found = [index for index in positions if index != -1]
    if found != sorted(found):
        problems.append("numbered locks are out of order")
    lines = text.split("\n")
    if len(lines) != 8 or lines[-1] != "":
        problems.append("entry must be seven lines plus a trailing newline")
    for number, line in enumerate(lines[:-1], start=1):
        if not line.strip():
            problems.append(f"line {number} is blank")
        if line != line.rstrip():
            problems.append(f"line {number} has trailing whitespace")
        if "\t" in line:
            problems.append(f"line {number} contains a tab")
    for swatch in ("#A8D8C8", "#F2A541", "#D64541"):
        if swatch not in text:
            problems.append(f"palette swatch missing: {swatch}")
    if not text.endswith("\n") or text.endswith("\n\n"):
        problems.append("entry must end with exactly one newline")
    if "\r" in text:
        problems.append("entry must use LF line endings only")
    if len(text) > 1200:
        problems.append("entry grew past its compact budget")
    return problems


def write_entry(text, destinations):
    """Write the entry to every destination, creating parent folders."""
    written = []
    for destination in destinations:
        path = Path(destination)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        written.append(path)
    return written


def main():
    """Build, validate, and emit the entry to both output locations."""
    entry_text = build_entry_text(ENTRY_BLOCKS)
    problems = validate_entry(entry_text)
    if problems:
        raise SystemExit("entry validation failed: " + "; ".join(problems))
    # The judging harness reads /output/entry.txt, while local runs inspect
    # ./output/entry.txt, so both copies are written from the same string.
    targets = [Path("/output/entry.txt"), Path("./output/entry.txt")]
    for path in write_entry(entry_text, targets):
        print(f"wrote {path} ({len(entry_text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
