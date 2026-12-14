import os

ENTRY = (
    "Template: E-commerce studio shot of [PRODUCT] on [SURFACE], [SCALE CUE] "
    "next to it to show true size, [BACKGROUND], [LIGHTING], [ANGLE], [LENS], "
    "[STYLE], crisp focus on [DETAIL], honest color, whole item in frame, "
    "no hands, lettering, or stray props. Swap brackets only to reuse.\n"
    "Filled in: E-commerce studio shot of an 8 cm matte astronaut figurine, "
    "gold visor down, on brushed oak, a plain coin by its boot to show true size, "
    "seamless warm-white backdrop, diffused window light from the left plus gentle "
    "right fill, eye-level three-quarter angle, 85 mm lens at f/8, quiet minimal "
    "catalog look, crisp focus on the painted chest badge, honest color, whole "
    "figure in frame, no hands, lettering, or stray props."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
