from abc import ABC, abstractmethod

from src.core.position import Position


class Protocol(ABC):

    @abstractmethod
    def encode(self, position: Position) -> bytes:
        """Convert a Position into a protocol packet."""
        raise NotImplementedError

    @abstractmethod
    def decode(self, data: bytes):
        """Decode a protocol packet."""
        raise NotImplementedError

    @abstractmethod
    def metadata(self) -> dict:
        """Return basic protocol information."""
        raise NotImplementedError
