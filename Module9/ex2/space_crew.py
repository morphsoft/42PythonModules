from datetime import datetime
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(Enum):
    """Crew ranks, from the lowest to the highest."""

    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    """One person of the crew."""

    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    """A mission and its whole crew, with the safety requirements."""

    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def check_safety_rules(self) -> "SpaceMission":
        """Check the rules that look at the crew as a group."""
        if not self.mission_id.startswith("M"):
            raise ValueError('Mission ID must start with "M"')
        leaders = (Rank.COMMANDER, Rank.CAPTAIN)
        if not any(member.rank in leaders for member in self.crew):
            raise ValueError(
                "Mission must have at least one Commander or Captain")
        experienced = [member for member in self.crew
                       if member.years_experience >= 5]
        if self.duration_days > 365 and len(experienced) < len(self.crew) / 2:
            raise ValueError("Long missions (> 365 days) need 50% "
                             "experienced crew (5+ years)")
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")
        return self


def show_mission(mission: SpaceMission) -> None:
    """Print the mission and every member of its crew."""
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(f"- {member.name} ({member.rank.value}) "
              f"- {member.specialization}")


def try_mission(data: dict[str, Any]) -> None:
    """Build a mission and print it, or print why it was refused."""
    try:
        mission = SpaceMission(**data)
    except ValidationError as error:
        print("Expected validation error:")
        for problem in error.errors():
            # Pydantic puts "Value error, " before our own messages.
            print(problem["msg"].removeprefix("Value error, "))
        return
    print("Valid mission created:")
    show_mission(mission)


def main() -> None:
    """Validate a correct mission, then one without a leader."""
    sarah = {
        "member_id": "CM001",
        "name": "Sarah Connor",
        "rank": "commander",
        "age": 45,
        "specialization": "Mission Command",
        "years_experience": 20,
    }
    john = {
        "member_id": "CM002",
        "name": "John Smith",
        "rank": "lieutenant",
        "age": 35,
        "specialization": "Navigation",
        "years_experience": 10,
    }
    alice = {
        "member_id": "CM003",
        "name": "Alice Johnson",
        "rank": "officer",
        "age": 28,
        "specialization": "Engineering",
        "years_experience": 3,
    }
    valid_data: dict[str, Any] = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": "2024-09-01T08:00:00",
        "duration_days": 900,
        "crew": [sarah, john, alice],
        "budget_millions": 2500.0,
    }
    invalid_data = {**valid_data, "crew": [john, alice]}

    print("Space Mission Crew Validation")
    print("=" * 41)
    try_mission(valid_data)
    print()
    print("=" * 41)
    try_mission(invalid_data)


if __name__ == "__main__":
    main()
