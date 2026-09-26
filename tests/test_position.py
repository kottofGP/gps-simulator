from datetime import datetime, timezone

import pytest

from src.core.position import Position


def test_position_creation():
    position = Position(
        latitude=13.6929,
        longitude=-89.2182,
        speed=40.0,
        heading=90.0,
    )

    assert position.latitude == 13.6929
    assert position.longitude == -89.2182
    assert position.speed == 40.0
    assert position.heading == 90.0
    assert position.timestamp is not None
    assert position.timestamp.tzinfo == timezone.utc


def test_position_with_timestamp():
    timestamp = datetime(2026, 9, 25, 12, 0, tzinfo=timezone.utc)

    position = Position(
        latitude=13.6929,
        longitude=-89.2182,
        timestamp=timestamp,
    )

    assert position.timestamp == timestamp


def test_invalid_latitude():
    with pytest.raises(ValueError):
        Position(latitude=91.0, longitude=-89.0)


def test_invalid_longitude():
    with pytest.raises(ValueError):
        Position(latitude=13.0, longitude=-181.0)


def test_invalid_speed():
    with pytest.raises(ValueError):
        Position(latitude=13.0, longitude=-89.0, speed=-1.0)


def test_invalid_heading():
    with pytest.raises(ValueError):
        Position(latitude=13.0, longitude=-89.0, heading=361.0)
