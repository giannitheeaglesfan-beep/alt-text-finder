from image import Image

def main():
    with open("practice.md") as f:
        contents = f.read()
    line = 1
    print("These images have no descriptions:")
    for split in contents.splitlines():
        if "![" in split:
            start = split.find("![")
            while start != -1:
                end = split.find("]", start)
                descr = split[start + 2:end]
                nameStart = split.find("(", end)
                nameEnd = split.find(")", nameStart)
                name = split[nameStart + 1:nameEnd]
                image = Image("practice.md", line, name, descr)
                if descr == "":
                    print(image)
                start = split.find("![", end)

        line += 1


if __name__ == "__main__":
    main()
