import os
from dotenv import load_dotenv
from pathlib import Path
from typing import List

load_dotenv()

DOC_PATH = os.getenv("DOC_PATH")
if DOC_PATH is None:
    raise ValueError("DOC_PATH is not set in .env")

DATA_PATH = Path(DOC_PATH)


def load_document(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"data at {path} not found")

    return path.read_text(encoding="utf-8")


def split_text(text: str, chunk_size=200, chunk_overlap=30) -> List[str]:
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - chunk_overlap

    return chunks


if __name__ == "__main__":
    raw_text = load_document(DATA_PATH)
    chunks = split_text(raw_text)

    print(f"total number of chunks created: {len(chunks)}")

    for i, chunk in enumerate(chunks, 1):
        print(f"Chunk {i}")
        print(chunk)
        print()
