"""Funniest One-Line World Prediction for 2030.

One line, at most 180 characters, written to entry.txt.
Drafted for this contest, then reviewed and rewritten with a second
model's feedback before this final version was kept.
"""
import os

TEXT = 'By 2030, your fridge will judge your midnight cheese, your car will negotiate with traffic, and your AI assistant will still text "so sorry, just saw this!" to plans you ignored.'


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 180, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
