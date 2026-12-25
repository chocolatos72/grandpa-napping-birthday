"""Grandpa napping through his own birthday surprise.

Entry program for the make.fun grandpa napping bounty: it places
the shipped square picture where the judge expects to find it. A
grandpa sleeps peacefully in his big blue armchair under a checked
blanket, glasses pushed up on his forehead, while three
grandchildren in party hats tiptoe in carrying a candle-lit
birthday cake, one finger to her lips, and a small dog in a party
hat joins in; balloons, bunting and wrapped presents burst around
the calm sleeper, who has not noticed a thing.
"""

from os import environ
from pathlib import Path
from shutil import copyfile


def deliver_picture() -> Path:
    picture = Path(__file__).resolve().with_name("grandpa.jpg")
    destination_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    copyfile(picture, destination)
    return destination


if __name__ == "__main__":
    deliver_picture()
