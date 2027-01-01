"""Split source code using separators chosen for the Python language."""

from langchain_text_splitters import Language, RecursiveCharacterTextSplitter


PYTHON_CODE = '''
import math


def circle_area(radius: float) -> float:
    """Return the area of a circle."""
    return math.pi * radius**2


def describe_circle(radius: float) -> str:
    area = circle_area(radius)
    return f"A circle with radius {radius} has area {area:.2f}."


if __name__ == "__main__":
    print(describe_circle(3))
'''


def main() -> None:
    splitter = RecursiveCharacterTextSplitter.from_language(
        language=Language.PYTHON,
        chunk_size=100,
        chunk_overlap=15,
    )

    chunks = splitter.split_text(PYTHON_CODE)
    for index, chunk in enumerate(chunks, start=1):
        print(f"Python chunk {index}:")
        print(chunk)
        print()


if __name__ == "__main__":
    main()
