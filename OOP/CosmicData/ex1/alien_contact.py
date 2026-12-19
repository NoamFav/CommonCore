from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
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
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def check_rules(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact must be verified")
        if (
            self.contact_type == ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                "Strong signal strength must include received messages"
            )
        return self


def main() -> None:
    data: dict[str, object] = {
        "contact_id": "AC_2024_001",
        "timestamp": "2024-07-08T23:47:00",
        "location": "Area 51, Nevada",
        "contact_type": "radio",
        "signal_strength": 8.5,
        "duration_minutes": 45,
        "witness_count": 5,
        "message_received": "Greetings from Zeta Reticuli",
    }
    print("Alien Contact Log Validation\n" + "=" * 38)
    try:
        c = AlienContact.model_validate(data)
        print(
            f"Valid contact report:\nID: {c.contact_id}\n"
            f"Type: {c.contact_type.value}\nLocation: {c.location}\n"
            f"Signal: {c.signal_strength}/10\n"
            f"Duration: {c.duration_minutes} minutes\n"
            f"Witnesses: {c.witness_count}\n"
            f"Message: '{c.message_received}'"
        )
        AlienContact.model_validate(
            {**data, "contact_type": "telepathic", "witness_count": 1}
        )
    except ValidationError as e:
        print("\n" + "=" * 38 + "\nExpected validation error:")
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
