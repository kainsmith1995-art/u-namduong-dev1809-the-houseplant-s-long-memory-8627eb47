from pathlib import Path


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(
        "Please take your time; my roots have stopped mistaking your apologies for rain.",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
