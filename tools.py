import os


def create_directory(path):
    os.makedirs(path, exist_ok=True)
    return f"Directory created: {path}"


def create_file(path):
    open(path, "w").close()
    return f"Created {path}"


def write_file(path, content):
    with open(path, "w", encoding="utf8") as f:
        f.write(content)

    return f"Wrote to {path}"


def read_file(path):
    with open(path, encoding="utf8") as f:
        return f.read()


TOOLS = {
    "create_directory": create_directory,
    "create_file": create_file,
    "write_file": write_file,
    "read_file": read_file,
}