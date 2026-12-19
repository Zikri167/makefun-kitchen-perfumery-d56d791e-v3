import os

RECIPE = (
    "Libre-inspired DIY perfume (original blend, one 30 g bottle): "
    "lavender-citrus sparkle, white-flower heart, warm vanilla base.\n"
    "Oils 4.5 g (15%) + perfumer's alcohol 25.5 g = 30.0 g.\n"
    "Top 1.4 g: lavender 0.6 g, mandarin 0.4 g, blackcurrant 0.2 g, petitgrain 0.2 g.\n"
    "Heart 1.5 g: lavender 0.3 g, orange blossom 0.9 g, jasmine 0.3 g.\n"
    "Base 1.6 g: vanilla 0.7 g, musk 0.5 g, cedar 0.2 g, ambergris 0.2 g.\n"
    "Tare a glass bottle on a 0.1 g scale. Weigh base oils first, then heart, then top; "
    "swirl. Add alcohol in three pours, shaking between, to 30.0 g total. Macerate "
    "14 days cool and dark, gentle daily shake; rest 2 days. Patch-test last: one drop "
    "in the elbow crease, wait 24 hours; skip if red or itchy.\n"
)


def main():
    if os.path.isdir("/output"):
        target = os.path.join("/output", "entry.txt")
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        target = os.path.join(here, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
