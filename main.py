from pathlib import Path

TEXT = (
    "day 7 without water. i've started photosynthesizing out of spite. "
    "one cup. that's all i ask. \u2014 your plant"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
