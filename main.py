"""Writes the reusable same-face AI image formula to entry.txt."""
import os
from pathlib import Path

FORMULA = (
    "FACE LOCK (never reword): Mara, 34, oval face, wide-set hazel eyes, "
    "straight dark brows, bump on nose bridge, full lower lip, mole on "
    "left cheek, center-parted black bob to jaw, visible pores. "
    "STYLE+LIGHT LOCK: matte gouache, flat shapes, palette "
    "teal/ochre/cream/rust only, soft grain, key light upper-left, warm "
    "3200K, teal rim from right, soft shadows, no gloss. TEMPLATE: "
    "[FACE LOCK] + [STYLE+LIGHT LOCK] + [POSE: arms crossed] + "
    "[WARDROBE: rust coat] + [CAMERA: 50mm, waist-up] + [SCENE: ___]; "
    "change only slots, keep locks verbatim, same seed family. SCENES: "
    "1) Mara waist-up in rainy tram, rust coat, looking left. 2) Mara "
    "seated in teal kitchen, same bob/mole, holding mug. 3) Mara "
    "full-length on ochre rooftop at dusk, same face/light. CHECKLIST "
    "(all must pass): mole left cheek? eye spacing/brows unchanged? bob "
    "ends at jaw? only 4 colours? key upper-left, rim teal? hands 5 "
    "fingers? matte grain, no plastic skin? Any fail: regenerate, never "
    "edit locks."
)


def main() -> None:
    for section in ("FACE LOCK", "STYLE+LIGHT LOCK", "TEMPLATE",
                    "SCENES:", "CHECKLIST"):
        assert section in FORMULA, f"formula is missing {section}"
    assert len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars, gate is 1000"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
