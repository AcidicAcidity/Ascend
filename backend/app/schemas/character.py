from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic.functional_validators import field_validator

Lang = Literal["ru", "en"]
Theme = Literal["black", "white", "retro"]

class CreateCharacter(BaseModel):
    name: str = Field(min_length=3, max_length=40)
    skin: Theme = "black"
    lang: Lang = "ru"

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        if v.strip() != v:
            raise ValueError("Имя не может начинаться/заканчиваться пробелом")
        if any(c.isdigit() for c in v):
            raise ValueError("Имя не может состоять из цифр")
        return v


class UpdateCharacter(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=40)
    xp_total: int | None = Field(default=None, ge=0)
    strength: int | None = Field(default=None, ge=0, le=100)
    health: int | None = Field(default=None, ge=0, le=100)
    resolve: int | None = Field(default=None, ge=0, le=100)
    craft: int | None = Field(default=None, ge=0, le=100)
    bonds: int | None = Field(default=None, ge=0, le=100)
    resting: bool | None = None
    resting_started_at: datetime | None = None
    # TODO: settings JSONB

class DeleteCharacter(BaseModel):
    id: int

class ReturnCharacter(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    xp_total: int
    strength: int
    health: int
    resolve: int
    craft: int
    bonds: int
    resting: bool
    resting_started_at: datetime | None
    skin: Theme
    lang: Lang
    intro_screen: bool
    settings: dict
    created_at: datetime


# TODO: дописать валидацию во все методы
