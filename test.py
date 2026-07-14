from app.ai.chunking.recursive_chunker import RecursiveChunker

text = """
Artificial Intelligence is transforming software engineering.

Machine learning enables computers to learn from data.

Large Language Models generate human-like text.
"""

chunker = RecursiveChunker()

chunks = chunker.chunk(
    text=text,
    metadata={
        "document_id": 10,
        "user_id": 5,
        "filename": "sample.pdf",
    },
)

for chunk in chunks:
    print("=" * 60)
    print(chunk.text)
    print()
    print(chunk.metadata)