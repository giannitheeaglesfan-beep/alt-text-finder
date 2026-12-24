from ast import While


def main():
    with open("practice.md") as f:
        contents = f.read()
    line = 1
    for split in contents.splitlines():
        if "![" in split:
            print(f"{line}: {split}")
            start = split.find("![")
            while start != -1:
                end = split.find("]", start)
                print(split[start + 2:end])
                start = split.find("![", end)

        line += 1


if __name__ == "__main__":
    main()
