import os

ENTRY = (
    "Kids, at 6:14 I texted 'I love you' to the pharmacy by mistake. "
    "They replied 'refill ready,' so I'm now in a committed relationship "
    "with my blood-pressure pills. Love, Grandpa"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
