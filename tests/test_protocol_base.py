import pytest

from src.protocols.base import Protocol


def test_protocol_is_abstract():
    with pytest.raises(TypeError):
        Protocol()
