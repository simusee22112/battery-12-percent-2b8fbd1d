import os

LINE = (
    "I'm not dying at 12%, I'm quitting: you ignored 47 low-battery "
    "warnings, opened camera and flashlight, called it 'one quick photo'."
)


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
