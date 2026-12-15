import os

LINES = [
    'Wulan Never Re-Dyes (swap [slots])',
    "1 SHEET front/3-4/profile/full+6 expr, grey bg. Anchor verbatim: 'Wulan 68, round face, left-part silver bun, right-cheek mole, 4.5-head body, indigo batik apron #1E3A5F, madder scarf #A63D2F, canting, R hand.' ΔE≤3; outfit/prop frozen.",
    "2 SHOT '[anchor]+[1 action]+[place/time], [WS/MS/CU+lens+move], 3200K side-light, hand-painted 2D; NEGATIVE face/hair/outfit change, extra fingers, text, morph prop.' 3-5s.",
    '3 LOCK seed417; sheet ref .8, LoRA/adapter .65; last frame→next first; wardrobe/prop fixed; bg plate/place, same light; cut on action; match eyeline.',
    '4 SOUND first: 1 warm alto, 145wpm Javanese lilt; ≤12 words/shot, /=pause; lip-sync to track; voice -16LUFS, ambience -24, 3-note gamelan motif, SFX on contact.',
    '5 QC reject ≥2/3 anchor misses; deflicker, inpaint face/hands, interpolate12→24fps, upscale2x, export1080x1920 H.264 -14LUFS.',
    'FIX drift→ref.9+less motion; flicker→deflicker; lips→shorten line, resync mouth; style→repeat style/negative.',
]


def build_entry():
    entry = ""
    for line in LINES:
        if entry:
            entry = entry + "\n" + line
        else:
            entry = line
    return entry


def write_entry(entry, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


def main():
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(entry, out_dir)
    print(entry)


if __name__ == "__main__":
    main()
