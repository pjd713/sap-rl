# tests/test_pet.py
"""
Basic tests for Pet class and data loading.
"""

from src.data import PET_DATA, get_pet_definition
from src.pet import Pet


def test_data_loading():
    """Verify that pet data loads correctly."""
    
    # Check that we loaded some pets
    assert len(PET_DATA) > 0, "No pets loaded"
    
    # Check that mosquito exists and has expected fields
    assert "mosquito" in PET_DATA
    mosquito_def = PET_DATA["mosquito"]
    assert mosquito_def["tier"] == 1
    assert mosquito_def["base_attack"] == 2
    assert mosquito_def["base_health"] == 2
    
    print(f"Loaded {len(PET_DATA)} pets")
    print(f"Mosquito definition: {mosquito_def}")


def test_pet_creation():
    """Verify that we can create pets from definitions."""
    
    mosquito = Pet.create("mosquito")
    
    assert mosquito.pet_id == "mosquito"
    assert mosquito.attack == 2
    assert mosquito.health == 2
    assert mosquito.level == 1
    assert mosquito.experience == 0
    assert mosquito.tier == 1
    
    print(f"Created pet: {mosquito}")


def test_pet_independence():
    """Verify that pet instances are independent."""
    
    pet1 = Pet.create("mosquito")
    pet2 = Pet.create("mosquito")
    
    # Modify pet1
    pet1.buff(attack=3, health=2)
    pet1.take_damage(1)
    
    # pet2 should be unaffected
    assert pet2.attack == 2, "pet2 attack was modified"
    assert pet2.health == 2, "pet2 health was modified"
    
    # pet1 should have changed
    assert pet1.attack == 5
    assert pet1.health == 3
    
    print(f"Pet1 after modifications: {pet1}")
    print(f"Pet2 unchanged: {pet2}")


def test_experience_and_leveling():
    """Verify experience and leveling mechanics."""
    
    pet = Pet.create("fish")
    
    assert pet.level == 1
    assert pet.experience == 0
    
    # Add 1 experience - not enough to level
    leveled = pet.add_experience(1)
    assert not leveled
    assert pet.level == 1
    assert pet.experience == 1
    
    # Add 1 more - should hit level 2 at 2 experience
    leveled = pet.add_experience(1)
    assert leveled
    assert pet.level == 2
    assert pet.experience == 2
    
    # Add 3 more - should hit level 3 at 5 experience
    leveled = pet.add_experience(3)
    assert leveled
    assert pet.level == 3
    assert pet.experience == 5
    
    # Can't level past 3
    leveled = pet.add_experience(10)
    assert not leveled
    assert pet.level == 3
    
    print(f"Final pet state: {pet}")


def test_damage_and_death():
    """Verify damage and alive checking."""
    
    pet = Pet.create("cricket")  # 1 attack, 3 health
    
    assert pet.is_alive
    
    pet.take_damage(2)
    assert pet.health == 1
    assert pet.is_alive
    
    pet.take_damage(1)
    assert pet.health == 0
    assert not pet.is_alive
    
    print("Damage and death mechanics working")


if __name__ == "__main__":
    # Run all tests
    test_data_loading()
    print("---")
    test_pet_creation()
    print("---")
    test_pet_independence()
    print("---")
    test_experience_and_leveling()
    print("---")
    test_damage_and_death()
    print("---")
    print("All tests passed!")