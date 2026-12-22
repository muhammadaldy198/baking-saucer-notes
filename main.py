# SPDX-License-Identifier: MIT
import os

# Radiator-free fern, baking here: surrender said out
# loud, winter left behind.
LINE = (
    "The fern sits away from the radiator. I bake above it "
    "all winter. I quit."
)


def main():
    # Gate: UTF-8 text, one line, 1-160 characters, not only white space.
    assert 1 <= len(LINE) <= 160
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
