import os

TEXT = (
    "day 7 without water. i've started photosynthesizing out of spite. "
    "one cup. that's all i ask. \u2014 your plant"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
