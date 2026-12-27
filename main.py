import os
from pathlib import Path
PARTS = [
    "One star: he took my battery out ",
    "before the steak hit the pan. ",
    "Dinner was an accident; ",
    "silencing the only honest critic ",
    "was premeditated.",
]
def main():
    text = "".join(PARTS)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
if __name__ == "__main__":
    main()
