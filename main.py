"""Write a short letter for a friend after a first crypto mistake."""

import os
from pathlib import Path

PARAGRAPHS = (
    "Dear friend,",
    (
        "I know that hot, hollow feeling — refreshing the balance like "
        "it might apologise and put the money back. It won't, and that "
        "doesn't make you foolish; it makes you someone whose first "
        "lesson arrived with a receipt."
    ),
    (
        "Here is the lesson I wish I had kept: never risk an amount "
        "whose loss would follow you into the next room. If losing it "
        "would change your sleep, it is too big, whatever the chart promised."
    ),
    (
        "You paid for knowledge most people only pretend to have. Rest "
        "tonight, write down what happened while it is honest, and come "
        "back smaller and slower. I'm still in your corner — first "
        "mistake, not final verdict."
    ),
    "— me",
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    letter = "\n\n".join(PARAGRAPHS)
    (out_dir / "entry.txt").write_bytes(letter.encode("utf-8"))


if __name__ == "__main__":
    main()
