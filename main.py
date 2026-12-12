import os

# Three cheap ingredients, one line, expensive taste.
# The trick is patience: low heat keeps the eggs glossy,
# and browned butter does the work cream usually gets credit for.
# Revised: kept the hotel-breakfast payoff, tightened the method verbs.
LINE = (
    "Eggs, butter, parmesan: whisk eggs with grated parmesan, scramble "
    "low and slow in browned butter, serve glossy and soft — it eats "
    "like a hotel breakfast."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
