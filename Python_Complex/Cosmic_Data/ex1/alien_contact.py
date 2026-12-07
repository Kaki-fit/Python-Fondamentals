from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def Custom_valid(self) -> 'AlienContact':
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        if self.contact_type == ContactType.TELEPATHIC:
            if self.witness_count < 3:
                raise ValueError("Telepatic contact requires"
                                 " at least 3 witnesses")
        if self.contact_type == ContactType.PHYSICAL:
            if self.is_verified is False:
                raise ValueError("The contacte needs to be"
                                 "verified")
        if self.signal_strength > 7.0:
            if self.message_received is None:
                raise ValueError("Strong signals (> 7.0) "
                                 "must include a received message")
        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("=" * 38)
    try:
        contact = AlienContact.model_validate({
            "contact_id": "AC_2024_001",
            "timestamp": "2024-03-12T22:15:00",
            "location": "Area 51, Nevada",
            "contact_type": "radio",
            "signal_strength": 8.5,
            "duration_minutes": 45,
            "witness_count": 5,
            "message_received": "Greetings from Zeta Reticuli",
        })
        print("Valid contact report:")
        print(f"ID: {contact.contact_id}")
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        print(f"Message: '{contact.message_received}'")
    except ValidationError as error:
        print(error)
    print("\n" + "=" * 38)
    try:
        AlienContact.model_validate({
            "contact_id": "AC_2024_002",
            "timestamp": "2024-03-13T03:00:00",
            "location": "Roswell, New Mexico",
            "contact_type": "telepathic",
            "signal_strength": 4.0,
            "duration_minutes": 20,
            "witness_count": 2,
        })
    except ValidationError as error:
        print("Expected validation error:")
        for err in error.errors():
            print(err["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
