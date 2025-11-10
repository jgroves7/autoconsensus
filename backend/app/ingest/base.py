from dataclasses import dataclass
from typing import Iterator

@dataclass
class RawReview:
    year: int
    make: str
    model: str
    title: str | None
    body: str | None
    rating: float | None
    url: str | None
    date: str | None

class Ingestor:
    def fetch(self) -> Iterator[RawReview]:
        raise NotImplementedError

