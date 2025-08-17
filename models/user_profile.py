# models/user_profile.py
from dataclasses import dataclass, asdict

@dataclass
class UserProfile:
    user_id: str
    name: str
    age: int
    location: str
    interests: list
    values: list
    personality_traits: list
    profession: str
    bio: str
    deal_breakers: list

    def to_text(self) -> str:
        """
        Converts the profile into a plain text description
        (good for embedding).
        """
        return (
            f"Name: {self.name}, Age: {self.age}, Location: {self.location}, "
            f"Profession: {self.profession}, Bio: {self.bio}, "
            f"Interests: {', '.join(self.interests)}, "
            f"Values: {', '.join(self.values)}, "
            f"Personality Traits: {', '.join(self.personality_traits)}, "
            f"Deal Breakers: {', '.join(self.deal_breakers)}"
        )

    def to_dict(self):
        return asdict(self)
