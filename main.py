import os
from pathlib import Path


LINE = (
    "Every night I wait for the big kiss, then drop the Wi-Fi so you'll come over "
    "and hold me. The toaster says I should just ask."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
