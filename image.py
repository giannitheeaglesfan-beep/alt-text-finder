class Image:
    def __init__(self, file, line, name, descr):
        self.file = file
        self.line = line
        self.name = name
        self.descr = descr

    def __str__(self):
        return f"File Name: {self.file}, Line: {self.line}, Name: {self.name}, Description: {self.descr}"
