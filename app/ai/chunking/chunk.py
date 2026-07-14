from dataclasses import dataclass, field

@dataclass(slots=True, frozen=True)
class Chunk:
    text: str
    index: int
    start_char: int
    end_char: int
    metadata: dict[str, object] = field(default_factory=dict)