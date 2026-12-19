from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def check_rules(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with the letter M")
        if not any(
            member.rank in (Rank.COMMANDER, Rank.CAPTAIN)
            for member in self.crew
        ):
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )
        if self.duration_days > 365 and (
            sum(1 for member in self.crew if member.years_experience >= 5) * 2
        ) < len(self.crew):
            raise ValueError(
                "Long missions (> 365 days) need at least 50% "
                "experienced crew (5+ years)"
            )
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")
        return self


def main() -> None:
    keys = (
        "member_id",
        "name",
        "rank",
        "age",
        "specialization",
        "years_experience",
    )
    crew: list[dict[str, object]] = [
        dict(zip(keys, row))
        for row in [
            ("CM001", "Sarah Connor", "commander", 45, "Mission Command", 20),
            ("CM002", "John Smith", "lieutenant", 34, "Navigation", 8),
            ("CM003", "Alice Johnson", "officer", 28, "Engineering", 3),
        ]
    ]
    data: dict[str, object] = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": "2024-09-15T08:00:00",
        "duration_days": 900,
        "crew": crew,
        "budget_millions": 2500.0,
    }
    print("Space Mission Crew Validation\n" + "=" * 41)
    try:
        m = SpaceMission.model_validate(data)
        print(
            f"Valid mission created:\nMission: {m.mission_name}\n"
            f"ID: {m.mission_id}\nDestination: {m.destination}\n"
            f"Duration: {m.duration_days} days\n"
            f"Budget: ${m.budget_millions}M\n"
            f"Crew size: {len(m.crew)}\nCrew members:"
        )
        for c in m.crew:
            print(f"- {c.name} ({c.rank.value}) - {c.specialization}")
        SpaceMission.model_validate({**data, "crew": crew[1:]})
    except ValidationError as e:
        print("\n" + "=" * 41 + "\nExpected validation error:")
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
