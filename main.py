"""make.fun entry: a four-line pitch for a haunted food-truck game."""

import os

TEXT = "Serve the Town\nA sleep-deprived chef, a haunted food truck, and one last service that could save the town — or serve it.\nIn the first 30 seconds you take a ghost's order, grab its cursed ingredient, and cook the memory it cannot let go of before the timer eats yours.\nEvery night reshuffles the menu, the hauntings and the customers, so no two services — and no two endings for the town — are ever the same."


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
