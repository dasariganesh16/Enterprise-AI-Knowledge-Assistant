from app.ai.chunking.split import Split

class Parser:
    """
    Parses text into Split objects while preserving
    the original character positions.
    """

    def parse(
        self,
        text: str,
        separator: str,
    ) -> list[Split]:
        print("Inside Parser.parse()")
        splits: list[Split] = []

        cursor = 0
        separator_length = len(separator)
        if separator == "":
            splits: list[Split] = []

            for index, character in enumerate(text):
                splits.append(
                    Split(
                        text=character,
                        start_char=index,
                        end_char=index + 1,
                    )
                )

            return splits
        while cursor < len(text):

            separator_index = text.find(separator, cursor)

            if separator_index == -1:
                piece = text[cursor:]

                if piece.strip():
                    leading_spaces = len(piece) - len(piece.lstrip())
                    trailing_spaces = len(piece) - len(piece.rstrip())

                    start = cursor + leading_spaces
                    end = len(text) - trailing_spaces
                    splits.append(
                        Split(
                            text=piece.strip(),
                            start_char=start,
                            end_char=end,
                        )
                    )

                break

            piece = text[cursor:separator_index]

            if piece.strip():
                leading_spaces = len(piece) - len(piece.lstrip())
                trailing_spaces = len(piece) - len(piece.rstrip())

                start = cursor + leading_spaces
                end = separator_index - trailing_spaces

                splits.append(
                    Split(
                        text=piece.strip(),
                        start_char=start,
                        end_char=end,
                    )
                )

            cursor = separator_index + separator_length

        return splits