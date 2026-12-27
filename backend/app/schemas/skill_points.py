from pydantic import BaseModel, Field

from app.enums.character_skill import CharacterSkill


class StatChange(BaseModel):
    skill: CharacterSkill
    amount: int = Field(ge=1)

class AddSkillPoints(BaseModel):
    changes: list[StatChange] = Field(min_length=1)

# Пример запроса для изменения статов
#
# {
#   "changes": [
#       {"skill": "strength", "amount": 2},
#       {"skill": "resolve", "amount": 1}
#   ]
# }
