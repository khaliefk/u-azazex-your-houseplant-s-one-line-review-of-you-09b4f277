import os

ENTRY = "He sings off-key into my leaves and calls it care. Terrible concert, excellent catering. Four stars. Would photosynthesize again."


def main():
    assert 1 <= len(ENTRY) <= 199, "entry length out of gate range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
