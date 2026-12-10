import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    line = "refactor: fixed one typo, then renamed 47 innocent files for consistency — nobody asked."
    assert 1 <= len(line) <= 160 and line.strip(), line
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
