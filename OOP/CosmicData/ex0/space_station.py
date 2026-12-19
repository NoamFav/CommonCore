from datetime import datetime

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    data: dict[str, object] = {
        "station_id": "ISS001",
        "name": "International Space Station",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": "2024-01-15T10:30:00",
    }
    print("Space Station Data Validation\n" + "=" * 40)
    try:
        s = SpaceStation.model_validate(data)
        print(
            f"Valid station created:\nID: {s.station_id}\nName: {s.name}\n"
            f"Crew: {s.crew_size} people\nPower: {s.power_level}%\n"
            f"Oxygen: {s.oxygen_level}%\nStatus: "
            f"{'Operational' if s.is_operational else 'Offline'}"
        )
        SpaceStation.model_validate({**data, "crew_size": 25})
    except ValidationError as e:
        print("\n" + "=" * 40 + "\nExpected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
