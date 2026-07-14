from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Split:
    text: str
    start_char: int
    end_char: int