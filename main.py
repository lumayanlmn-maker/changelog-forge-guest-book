"""Changelog Forge guest book."""

GUEST_BOOK = [
    {"name": "Stefan", "entry": "Changelog Forge"},
    {"name": "Nora", "entry": "Keep a Shop", "number": 76},
]


def main() -> None:
    print("Changelog Forge")
    for guest in GUEST_BOOK:
        print(f"{guest['name']}: {guest['entry']}")


if __name__ == "__main__":
    main()
