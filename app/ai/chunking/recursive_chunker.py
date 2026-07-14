from app.ai.chunking.chunk import Chunk
from app.ai.chunking.chunk_factory import ChunkFactory
from app.ai.chunking.parser import Parser
from app.ai.chunking.split import Split


class RecursiveChunker:

    DEFAULT_SEPARATORS = [
        "\n\n",
        "\n",
        ". ",
        " ",
        "",
    ]

    def __init__(
        self,
        chunk_size: int = 1000,
        separators: list[str] | None = None,
    ):
        self.chunk_size = chunk_size
        self.separators = separators or self.DEFAULT_SEPARATORS

        self.parser = Parser()
        self.factory = ChunkFactory()

    def chunk(
        self,
        text: str,
        metadata: dict[str, object] | None = None
    ) -> list[Chunk]:

        splits = self._recursive_split(
            text=text,
            offset=0,
            separator_index=0,
        )

        merged_groups = self._merge(splits)

        chunks: list[Chunk] = []

        for index, group in enumerate(merged_groups):
            chunks.append(
            self.factory.create(
                document=text,
                splits=group,
                index=index,
                metadata=metadata,
            )
        )

        return chunks

    def _recursive_split(
        self,
        text: str,
        offset: int,
        separator_index: int,
    ) -> list[Split]:

        # Base case
        if separator_index >= len(self.separators):
            return [
                Split(
                    text=text,
                    start_char=offset,
                    end_char=offset + len(text),
                )
            ]

        separator = self.separators[separator_index]

        splits = self.parser.parse(
            text=text,
            separator=separator,
        )

        result: list[Split] = []

        for split in splits:

            if len(split.text) <= self.chunk_size:

                result.append(
                    Split(
                        text=split.text,
                        start_char=offset + split.start_char,
                        end_char=offset + split.end_char,
                    )
                )

            else:

                result.extend(
                    self._recursive_split(
                        text=split.text,
                        offset=offset + split.start_char,
                        separator_index=separator_index + 1,
                    )
                )

        return result

    def _merge(
        self,
        splits: list[Split],
    ) -> list[list[Split]]:

        merged: list[list[Split]] = []

        current_group: list[Split] = []
        current_size = 0

        for split in splits:

            split_size = len(split.text)

            if (
                current_group
                and current_size + split_size > self.chunk_size
            ):
                merged.append(current_group)

                current_group = []
                current_size = 0

            current_group.append(split)
            current_size += split_size

        if current_group:
            merged.append(current_group)

        return merged