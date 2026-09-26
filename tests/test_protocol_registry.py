import pytest

from src.protocols.base import Protocol
from src.protocols.registry import get_protocol, register_protocol


class TestProtocol(Protocol):

    def encode(self, position):
        return b"test"

    def decode(self, data):
        return None

    def metadata(self):
        return {"name": "test"}


def test_register_and_get_protocol():
    register_protocol("test", TestProtocol)

    protocol = get_protocol("test")

    assert isinstance(protocol, TestProtocol)


def test_protocol_name_is_case_insensitive():
    register_protocol("TestCase", TestProtocol)

    protocol = get_protocol("testcase")

    assert isinstance(protocol, TestProtocol)


def test_unknown_protocol():
    with pytest.raises(ValueError):
        get_protocol("does-not-exist")
