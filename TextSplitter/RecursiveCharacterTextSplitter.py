"""Split plain text into overlapping chunks using a separator hierarchy."""

from langchain_text_splitters import RecursiveCharacterTextSplitter


def main() -> None:
    text = """LangChain provides tools for building applications with language models.

Text splitting helps prepare long documents for retrieval and processing.
The recursive splitter tries paragraphs first, then lines, words, and characters.
"""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=100,
        chunk_overlap=20,
        length_function=len,
        add_start_index=True,
    )

    chunks = splitter.create_documents([text])
    for index, chunk in enumerate(chunks, start=1):
        print(f"Chunk {index} (start: {chunk.metadata['start_index']}):")
        print(chunk.page_content)
        print()


if __name__ == "__main__":
    main()
