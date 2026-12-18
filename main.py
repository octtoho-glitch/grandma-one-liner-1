import os

# Grandma's one-finger text, typed while both pairs of reading glasses are missing.
TEXT = (
    "I typed this with one finger because your grandfather borrowed my "
    "reading glasses to find his reading glasses."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
