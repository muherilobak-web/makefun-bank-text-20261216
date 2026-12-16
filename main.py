"""Write one 2 A.M. bank-account text message to /output/entry.txt."""

import os

TEXT = (
    "ALERT 2:14 AM: $89.99 for a life-size cardboard Danny DeVito. "
    "Balance: $7.30. He lives with us now. He pays no rent."
)


def main() -> None:
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
