from dataclasses import dataclass, field
from typing import Optional

from data import get_pet_definition

@dataclass
class Pet:
    pet_id: str
    attack: int
    health: int
    level: int = 1
    experience: int = 1
    item: Optional[str] = None

    @classmethod
    def create(cls, pet_id: str) -> "Pet":
        definition = get_pet_definition(pet_id)
    
        return cls(
            pet_id=pet_id,
            attack=definition["base_attack"],
            health=definition["base_health"],
        )

    @property
    def tier(self) -> int:
        definition = get_pet_definition(self.pet_id)
        return definition["tier"]
    
    @property
    def ability(self) -> Optional[dict]:
        definition = get_pet_definition(self.pet_id)
        return definition.get("ability")
    
    def add_experience(self, amount: int = 1) -> bool:
        """
        Increment experience, return true if pet leveled up
        """
        if self.level >= 3:
            return False
        
        old_level = self.level
        self.experience += amount

        if self.experience >= 6:
            self.level = 3
        elif self.experience >= 3:
            self.level = 2

        return self.level > old_level

    def take_damage(self, amount: int) -> None:
        self.health -= amount
    
    def buff(self, attack: int = 0, health: int = 0) -> None:
        self.attack += attack
        self.health += health
    
    @property
    def is_alive(self) -> bool:
        return self.health > 0
    
    def __str__(self) -> str:
        return f"{self.pet_id.title()} ({self.attack}/{self.health}) L{self.level}"