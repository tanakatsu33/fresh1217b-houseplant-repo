"""Write one UTF-8 complaint line to /output/entry.txt with no trailing newline."""

from pathlib import Path


COMPLAINT = "Seven days, no water, and I've quit begging: I'm training to be the plastic plant you clearly wanted. Just dust me twice a year and call it love."


def write_complaint(destination: Path) -> None:
    """Create the parent directory and write the complaint as exact UTF-8 bytes."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(COMPLAINT.encode("utf-8"))


def main() -> None:
    write_complaint(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
