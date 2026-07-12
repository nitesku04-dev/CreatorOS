from app.services.config_loader import load_character


def create_character(topic: str):

    character = load_character()

    return character
