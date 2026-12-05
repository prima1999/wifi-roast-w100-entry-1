import os

PARTS = [
    "My Wi-Fi shows five bars,",
    "drops every call at 'one last thing,'",
    "freezes my face mid-blink,",
    "and only works in one corner,",
    "where I sit like a houseplant",
    "begging the router for light.",
]


def main():
    text = " ".join(PARTS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
