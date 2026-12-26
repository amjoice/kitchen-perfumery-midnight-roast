"""Write the Midnight Roast inspired-by perfume recipe to /output/entry.txt.

Original small-batch recipe built on the publicly known Black Opium notes:
black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli and cedar. Coffee outweighs vanilla 6:5 so the blend stays dark
and bitter rather than turning into a sweet cafe drink.
"""

import os

RECIPE = """Midnight Roast (original, inspired-by) — 30 g EDP, 16.7% concentrate
Weigh (cosmetic-grade, within supplier IFRA limits): perfumer's alcohol 25.00 g; black coffee absolute 1.80 g; vanilla oleoresin 1.50 g; jasmine absolute 0.45 g; orange blossom absolute 0.30 g; pear fragrance oil 0.30 g; pink pepper oil 0.15 g; patchouli oil 0.30 g; cedarwood oil 0.20 g.
Mix: in an amber bottle, swirl patchouli, cedar, coffee and vanilla into half the alcohol till dissolved. Add jasmine, orange blossom, pear, pink pepper, then remaining alcohol. Cap, shake 30 s.
Macerate 14 days dark, shaking daily in week 1. Coffee-filter into a spray bottle; cure 7 more days.
Coffee outweighs vanilla 6:5 — dark and bitter, never a sweet cafe drink; vanilla only rounds the edges. Florals lift, pear sparkles briefly, patchouli/cedar ground the dry-down.
Patch test: 1 drop inside elbow, wait 24–48 h; don't use if it itches/reddens. Avoid eyes/broken skin. Flammable: keep from heat/flame. Label ingredients + date."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
