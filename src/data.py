import yaml
from pathlib import Path

def load_yaml(filepath: Path) -> dict:
    with open(filepath, 'r') as f:
        return yaml.safe_load(f)

def load_pet_data(filepath: Path) -> dict:
    raw_data = load_yaml(filepath)

    pets = raw_data.get("pets", {})

    tokens = raw_data.get("tokens", {})
    for token_id, token_data in tokens.items()
        token_data["is_token"] = True
        pets[token_id] = token_data
    
    return pets

DATA_DIR = Path(__file__).parent.parent / "data"

PET_DATA = load_pet_data(DATA_DIR / "pets.yaml")

def get_pet_definition(pet_id: str) -> dict:
    return PET_DATA[pet_id]
