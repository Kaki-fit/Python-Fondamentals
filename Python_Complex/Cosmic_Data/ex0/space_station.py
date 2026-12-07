from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("="*40)
    try:
        st = SpaceStation.model_validate({
            "station_id": "ISS001",
            "name": "International Space Station",
            "crew_size": 6,
            "power_level": 85.5,
            "oxygen_level": 92.3,
            "last_maintenance": "2024-12-01T10:00:00",

        })
        print("Valid station created")
        print(f"ID: {st.station_id}")
        print(f"Name: {st.name}")
        print(f"Crew: {st.crew_size}")
        print(f"Power: {st.power_level}")
        print(f"Oxygen: {st.oxygen_level}")
        op = "Operational" if st.is_operational else "Offline"
        print(f"Status: {op}\n")
    except ValidationError as error:
        print(f"{error}")
    print("="*40)
    try:
        SpaceStation(
            station_id="BAD001",
            name="Overcrowded Station",
            crew_size=25,
            power_level=50.0,
            oxygen_level=50.0,
            last_maintenance=datetime.fromisoformat("2026-12-01T10:00:00"),
            )
    except ValidationError as error:
        print("Expected validation error:")
        for err in error.errors():
            print(err["msg"])


if __name__ == "__main__":
    main()
