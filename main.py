import os
PARTS = [
    "One star: he took my battery out ",
    "before the steak hit the pan. ",
    "Dinner was an accident; ",
    "silencing the only honest critic ",
    "was premeditated.",
]
def main():
    text = "".join(PARTS); d = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "entry.txt"), "w", encoding="utf-8").write(text); print(text)
if __name__ == "__main__":
    main()
