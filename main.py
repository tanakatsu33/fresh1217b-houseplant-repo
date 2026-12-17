from pathlib import Path


COMPLAINT = "Seven days, no water, and I've quit begging: I'm training to be the plastic plant you clearly wanted. Just dust me twice a year and call it love."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(COMPLAINT.encode("utf-8"))


if __name__ == "__main__":
    main()
