import os
from pathlib import Path


LINE = "I keep dropping the Wi-Fi so you'll come over; the toaster says that's not flirting, it's a service outage. Kiss me before the router starts asking questions."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
