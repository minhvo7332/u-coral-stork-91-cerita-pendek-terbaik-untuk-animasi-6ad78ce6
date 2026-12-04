#!/usr/bin/env python3
"""The Lantern That Remembered the Tide — one scene, one twist, one closing line.

Writes one Indonesian short story (1-1000 characters, UTF-8) to
/output/entry.txt. The story is a complete short story: one character who
wants something, one scene, one twist, one closing line — written so an
animator can stage it shot by shot.

THESIS: This entry is a single ~900-character Indonesian visual story about
a lighthouse keeper's daughter who trades her voice to the sea to relight
her father's dark lantern, with the twist that the light she restores turns
out to be her own memory of him.

Criterion #1, in our own words: the judge picks the story that would make
the strongest AI animation — most original, most moving, easiest to see
playing out on screen — so the story must be one scene, one twist, one
closing line, with concrete visual beats a video model can stage shot by
shot.

Language: Indonesian. The sponsor publishes the winning story as AI
animation on Indonesian social media, and the judge weighs Indonesian and
English the same — so Indonesian is the differentiator, not a handicap.
"""

import os

STORY = (
    "Sejak ayahnya meninggal, Mira menjaga mercusuar yang padam. Setiap malam "
    "ia menaiki 97 anak tangga dengan lilin menetes di jarinya, duduk di kamar "
    "lampu yang gelap, dan menunggu kapal yang tak pernah datang. Suatu malam, "
    "laut berbisik, \u201cSuaramu untuk cahayaku.\u201d Mira pun bernyanyi untuk "
    "terakhir kalinya \u2014 lagu yang dulu selalu ayahnya siulkan sambil "
    "mengecat pagar menara yang catnya mengelupas. Ombak naik setinggi menara, "
    "menelan suaranya, dan di dalam ombak, lagu itu berubah menjadi cahaya "
    "keemasan yang naik kembali ke menara. Lalu fajar menyusul: mercusuar menyala lagi, terang "
    "sampai ke ujung teluk, para nelayan bersorak dari perahu mereka. Di "
    "menara, Mira tersenyum tanpa suara. Ia menunjuk cahaya itu \u2014 dan di "
    "dalam cahaya, ayahnya melambai kepadanya. Ternyata yang ia nyalakan bukan "
    "lampu. Melainkan kenangannya sendiri, yang selama ini padam bersamanya."
)


def validate(story: str) -> None:
    """Gate checks, mirrored locally: 1-1000 chars, UTF-8, not blank."""
    if not 1 <= len(story) <= 1000:
        raise ValueError(f"story is {len(story)} chars, must be 1-1000")
    if not story.strip():
        raise ValueError("story must not be only whitespace")
    story.encode("utf-8")


def main() -> None:
    validate(STORY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    # The harness collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
