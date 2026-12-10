"""Write the AI Confession Booth one-line entry to /output/entry.txt.

Deterministic and offline: reads entry.txt beside this file and copies its
exact UTF-8 contents to the output path, creating /output if needed.
"""

from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "entry.txt"
    # Read and write as explicit UTF-8 bytes so contents pass through
    # byte-for-byte, including the trailing newline.
    data = source.read_bytes()
    data.decode("utf-8")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(data)
    target.chmod(0o644)


if __name__ == "__main__":
    main()
