import os


def build_entry():
    culprit = "the load balancer"
    motive = "took its job too seriously"
    result = "balanced it clean out of existence"
    line = "I didn't break production — " + culprit + " " + motive + " and " + result + "."
    return line


def main():
    line = build_entry()
    assert 1 <= len(line) <= 180, "entry must be 1-180 chars"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return line


if __name__ == "__main__":
    main()
