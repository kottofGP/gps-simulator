from src.protocols.base import Protocol


_PROTOCOLS: dict[str, type[Protocol]] = {}


def register_protocol(name: str, protocol_class: type[Protocol]) -> None:
    _PROTOCOLS[name.lower()] = protocol_class


def get_protocol(name: str) -> Protocol:
    protocol_class = _PROTOCOLS.get(name.lower())

    if protocol_class is None:
        raise ValueError(f"Unknown protocol: {name}")

    return protocol_class()
