"""Write one funny excuse for oversleeping to the entry file."""

import os

ENTRY = (
    "My bed has a loyalty program: stay five minutes, get forty free. "
    "I redeemed it twice and reached Gold status."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters: {len(ENTRY)}"
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
