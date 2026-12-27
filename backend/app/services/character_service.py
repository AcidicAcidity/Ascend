from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.util import defaultdict

from backend.app.db import async_session
from backend.app.enums.character_skill import CharacterSkill
from backend.app.exceptions.character_exceptions import (
    STAT_MAX,
    CharacterAlreadyExistsError,
    CharacterNotFoundError,
    StatLimitExceedError,
)
from backend.app.models.character import Character
from backend.app.schemas.character import CreateCharacter


async def create_character(user_id: int, data: CreateCharacter) -> Character:
    async with async_session() as session:
        stmt = select(Character).where(Character.user_id == user_id)
        result = await session.execute(stmt)

        if result.scalar_one_or_none() is not None:
            raise CharacterAlreadyExistsError

        character = Character(
            user_id = user_id,
            name = data.name,
            skin = data.skin,
            lang = data.lang
        )
        session.add(character)

        try:
            await session.commit()
        except IntegrityError:
            await session.rollback()
            raise CharacterAlreadyExistsError

        await session.refresh(character)
        return character


async def delete_character(id: int) -> bool:
    async with async_session() as session:
        stmt = select(Character).where(Character.id == id)
        result = await session.execute(stmt)
        character = result.scalar_one_or_none()

        if character is None:
            raise CharacterNotFoundError

        await session.delete(Character)
        await session.commit()
        return True

async def add_xp(id: int, xp: int) -> Character | None:
    async with async_session() as session:
        stmt = select(Character).where(Character.id == id)
        result = await session.execute(stmt)
        character = result.scalar_one_or_none()

        if character is None:
            return None

        character.xp_total += xp
        await session.commit()
        await session.refresh(character)
        return character

async def add_skill_point(id: int, changes: list[dict]) -> Character:
    totals: dict[str, int] = defaultdict(int)
    for ch in changes:
        totals[ch["skill"].value] += ch["amount"]

    async with async_session() as session:
        stmt = select(Character).where(Character.id == id)
        result = await session.execute(stmt)
        character = result.scalar_one_or_none()

        if character is None:
            raise CharacterNotFoundError

        for field, delta in totals.items():
            new_value = getattr(character, field) + delta
            if new_value > STAT_MAX:
                raise StatLimitExceedError(CharacterSkill(field), new_value)
            setattr(character, field, new_value)

        await session.commit()
        await session.refresh(character)
        return character
