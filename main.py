def main():
    with open("practice.md") as f:
        contents = f.read()
    line = 1
    for split in contents.splitlines():
        print(f"{line}: {split}")
        line += 1


if __name__ == "__main__":
    main()
