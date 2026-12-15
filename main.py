#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by La Vie Est Belle.

The blend is an original kitchen-table interpretation of the fragrance's
public notes only.  Amounts are kept in data below so the program can
prove, before writing anything, that the fragrance oils and the alcohol
add up to the stated 30.0 g batch.
"""

import os
import shutil


# (section, note, grams of skin-safe fragrance oil)
NOTES = [
    ("Top", "blackcurrant", 0.4),
    ("Top", "pear", 0.7),
    ("Heart", "iris", 0.9),
    ("Heart", "jasmine", 0.7),
    ("Heart", "orange blossom", 0.7),
    ("Base", "praline", 1.0),
    ("Base", "vanilla", 0.7),
    ("Base", "patchouli", 0.4),
    ("Base", "tonka bean", 0.5),
]

ALCOHOL_GRAMS = 24.0
BATCH_GRAMS = 30.0


def grouped_notes():
    """Return the notes as three readable lines, in top-to-base order."""
    lines = []
    for section in ("Top", "Heart", "Base"):
        items = [
            f"{name} {grams:.1f}g"
            for group, name, grams in NOTES
            if group == section
        ]
        lines.append(f"{section}: " + ", ".join(items) + ".")
    return lines


def build_recipe():
    oil_total = round(sum(grams for _, _, grams in NOTES), 10)
    assert oil_total == 6.0, oil_total
    assert oil_total + ALCOHOL_GRAMS == BATCH_GRAMS

    lines = [
        "Sweet Iris Praline, inspired by La Vie Est Belle — 30.0g batch",
        "Skin-safe fragrance oils, 6.0g total, on a 0.1g scale:",
        *grouped_notes(),
        "Plus perfumer's alcohol 24.0g (6.0 + 24.0 = 30.0g).",
        (
            "Mix: set a clean dark-glass spray bottle on the scale and tare "
            "it. With a pipette, weigh in base, heart, then top oils, taring "
            "after each. Swirl, add the alcohol, cap, shake 30 seconds, "
            "label and date it."
        ),
        (
            "Macerate: keep capped in a cool, dark cupboard 14 days, shaking "
            "gently daily for the first 7 days, then rest it 2 days and "
            "test on a paper strip."
        ),
        (
            "Patch test: dab a little inside your elbow, wait 24 hours, and "
            "do not wear it if redness or itching appears."
        ),
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    return text


def write_entry(text):
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the children: /output may be a bind mount in the grader,
    # so the directory itself must never be removed.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    write_entry(build_recipe())
