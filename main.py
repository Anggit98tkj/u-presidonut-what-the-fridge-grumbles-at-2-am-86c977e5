"""What the Fridge Grumbles at 2 AM: one original complaint line."""

import os

LINE = (
    "2 a.m., back to visit the unnamed soup again. "
    "Nine days in me, it's not leftovers anymore, "
    "it's a tenant with squatter's rights."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
