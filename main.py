import os

ENTRY = "He sings off-key into my leaves and calls it care. Terrible concert, excellent catering. Four stars. Would photosynthesize again."


def validate(text):
    """Check that text fits the entry gate: 1-199 characters and not blank."""
    assert 1 <= len(text) <= 199, "entry length out of gate range"
    assert text.strip(), "entry must not be only whitespace"


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt on OSError."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


def main():
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
