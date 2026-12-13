import os
from pathlib import Path

ENTRY = """Palermo at 8:04 (30ml): Maya's bright Coco-inspired spray, made in one afternoon.
Need: 30ml amber spray bottle, pipette, small glass.
1 Base in glass: patchouli 5 drops, vetiver 4, vanilla 6, white musk 5.
2 Heart: May rose 8, jasmine 6, lychee fragrance oil 6.
3 Top: Sicilian orange 12, bergamot 10. Swirl 20 seconds after each layer.
4 Stir in 24ml perfumer's alcohol (or 190-proof vodka), then 3ml distilled water slowly.
5 Funnel into bottle (if cloudy, pour through a coffee filter first), cap, shake 10 times, rest 2 hours cool/dark (lovelier tomorrow). Label with date.
Test: 1 spray on paper; sniff at 0, 15, 60 min for citrus to rose-lychee to musk, then patch-test wrist. Keep from flame/eyes. Two sprays: neck + sleeve.
"""


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
