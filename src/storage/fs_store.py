from pathlib import Path

class FileSystemStore:
    def __init__(self, base="out"):
        self.base = Path(base)
        self.base.mkdir(exist_ok=True)

    def save(self, filename: str, data: bytes) -> str:
        path = self.base / filename
        with open(path, "wb") as f:
            f.write(data)
        return str(path)
