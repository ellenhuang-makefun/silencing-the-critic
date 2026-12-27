"""Print the smoke detector review and write it to the output directory."""

import os
from pathlib import Path


PARTS = [
    "One star: he took my battery out ",
    "before the steak hit the pan. ",
    "Dinner was an accident; ",
    "silencing the only honest critic ",
    "was premeditated.",
]



def entry_text():
    return "".join(PARTS)



def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))



def main():
    text = entry_text()
    assert 1 <= len(text) <= 180
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")
    print(text)



if __name__ == "__main__":
    main()
