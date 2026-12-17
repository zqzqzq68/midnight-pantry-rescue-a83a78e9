"""Midnight Pantry Rescue: sardine and lemon spaghetti card.

Writes one recipe card (600-950 characters) to /output/entry.txt.
Only pantry staples: dried spaghetti, a tin of sardines, stale bread,
garlic, chilli flakes and lemon. One pot, one pan, about 12 minutes.
"""

from pathlib import Path

CARD = """SARDINE, LEMON & CRISP-CRUMB SPAGHETTI (serves 1, 12 min)
Need: 100g spaghetti; 1 tin sardines in oil (90-120g); 30g stale-bread
crumbs; 1 sliced garlic clove; 1/2 tsp chilli flakes; zest and juice of
1/2 lemon; salt, black pepper.
1. Boil pasta in well-salted water, 1 min less than the packet. Save
120ml pasta water; drain.
2. Meanwhile, medium pan: fry crumbs in 1 tbsp oil from the tin 2-3 min
till deep golden. Tip out; pinch of salt.
3. Same pan, low: rest of the tin oil, garlic, chilli — 30 seconds only,
fragrant, never browned.
4. Sardines in: mash half into the oil, leave half chunky. Warm 1 min.
5. Pasta in with 80ml saved water. Toss hard 60-90 seconds on medium
till glossy; splash in more if dry.
6. Off the heat: lemon zest and juice, lots of pepper. Taste first —
the sardines may have salted it enough.
Pro tip: crumbs on top at the table, never stirred in, or they go
soft in the sauce. No lemon? 1 tsp vinegar rescues it."""

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(CARD + "\n", encoding="utf-8")
    print(CARD)


if __name__ == "__main__":
    main()
