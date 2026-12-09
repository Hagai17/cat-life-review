"""Write the cat's one-line review of its human's life choices."""

import os

LINE = (
    "They gave their twenties to a job, their money to rent, their "
    "evenings to someone who feared me, and ask why I sleep on their "
    "laptop. It's warm. They used to be."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
