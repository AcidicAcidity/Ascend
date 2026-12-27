from app.enums.character_skill import CharacterSkill


class CharacterNotFoundError(Exception):
    """Персонаж не найден"""

class CharacterAlreadyExistsError(Exception):
    """У пользователя уже есть персонаж"""

class StatLimitExceedError(Exception):
    def __init__(self, skill: CharacterSkill, value: int):
        self.skill = skill
        self.value = value
        super().__init__(f"{skill.value} превысил лимит {value}")

STAT_MAX = 100
