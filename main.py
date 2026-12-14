# make.fun bounty entry writer.
# Writes the exact one-line entry to /output/entry.txt when writable,
# otherwise to ./entry.txt next to this script, as UTF-8 with a trailing newline.
import os

ENTRY = "3% left. You filmed a sunset for nobody, ignored three chargers, and now I am the emergency."

CANDIDATES = [
    "/output/entry.txt",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
]


def main() -> None:
    data = (ENTRY + "\n").encode("utf-8")
    last_error = None
    for path in CANDIDATES:
        try:
            directory = os.path.dirname(path)
            if directory and not os.path.isdir(directory):
                os.makedirs(directory, exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
