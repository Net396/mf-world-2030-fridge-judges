"""Funniest One-Line World Prediction for 2030.

One line, at most 180 characters, written to entry.txt.
Eerily plausible everyday life, with the flaky text as punchline.
"""
import os

# Midnight cheese is a funnier visual than oat milk, and the AI
# sending the classic flaky text ties it to 2030 while keeping
# the prediction eerily plausible rather than sci-fi.
TEXT = (
    "By 2030, your fridge will judge your midnight cheese, your "
    "car will negotiate with traffic, and your AI assistant will "
    "still text \"so sorry, just saw this!\" to plans you ignored."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 180, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
