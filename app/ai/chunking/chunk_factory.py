from app.ai.chunking.chunk import Chunk
from app.ai.chunking.split import Split


class ChunkFactory:

    @staticmethod
    def create(
        document: str,
        splits: list[Split],
        index: int,
        metadata: dict[str, object] | None = None,
    ) -> Chunk:

        start_char = splits[0].start_char
        end_char = splits[-1].end_char

        text = document[start_char:end_char]

        return Chunk(
            text=text,
            index=index,
            start_char=start_char,
            end_char=end_char,
            metadata=metadata or {},
        )