from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    """Vital statistics reported by one space station."""

    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def show_station(station: SpaceStation) -> None:
    """Print the main data of a station."""
    status = "Operational" if station.is_operational else "Offline"
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print(f"Status: {status}")


def try_station(data: dict[str, Any]) -> None:
    """Build a station and print it, or print why it was refused."""
    try:
        station = SpaceStation(**data)
    except ValidationError as error:
        print("Expected validation error:")
        for problem in error.errors():
            print(problem["msg"])
        return
    print("Valid station created:")
    show_station(station)


def main() -> None:
    """Validate a correct station, then one with too many people."""
    # The date is a string on purpose: Pydantic turns it into a datetime.
    valid_data: dict[str, Any] = {
        "station_id": "ISS001",
        "name": "International Space Station",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": "2024-01-15T10:30:00",
    }
    invalid_data = {**valid_data, "crew_size": 25}

    print("Space Station Data Validation")
    print("=" * 40)
    try_station(valid_data)
    print()
    print("=" * 40)
    try_station(invalid_data)


if __name__ == "__main__":
    main()
