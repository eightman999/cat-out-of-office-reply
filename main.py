import os
import pathlib

LINE = "Out of office: I am asleep on your keyboard until Thursday; for urgent matters, shake the treat bag twice."


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n")


if __name__ == "__main__":
    main()
