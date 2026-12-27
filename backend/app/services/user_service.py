import password_service
from sqlalchemy import select

from backend.app.db import async_session
from backend.app.enums import user_role, user_status
from backend.app.exceptions.user_exceptions import UserNotFoundError
from backend.app.models.user import User


# Создаем нового пользователя
async def add_new_user(login: str, password: str,
    status: user_status.UserStatus | None = None, role: user_role.UserRole | None = None):
    hash_password = password_service.create_hash_password(password)

    user_kwargs = {"login": login, "password_hash": hash_password}

    if status is not None:
        user_kwargs["status"] = status
    if role is not None:
        user_kwargs["role"] = role


    async with async_session() as session:
        user = User(**user_kwargs)
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user


# Получаем информацию о пользователе
async def get_user(id: int):
    async with async_session() as session:
        stmt = select(User).where(User.id == id)
        result = await session.execute(stmt)
        return result.scalar_one_or_none()

async def delete_user(id: int) -> bool:
    async with async_session() as session:
        stmt = select(User).where(User.id == id)
        result = await session.execute(stmt)
        user = result.scalar_one_or_none()

        if user is None:
            raise UserNotFoundError

        await session.delete(user)
        await session.commit()
        return True

# Изменяем статус пользователя
async def change_status(id: int, status: user_status.UserStatus) -> User | None:
    async with async_session() as session:
        stmt = select(User).where(User.id == id)
        result = await session.execute(stmt)
        user = result.scalar_one_or_none()

        if user is None:
            raise UserNotFoundError

        user.status = status
        await session.commit()
        await session.refresh(user)
        return user

# Изменяем роль пользователя
async def change_role(id: int, role: user_role.UserRole) -> User | None:
    async with async_session() as session:
        stmt = select(User).where(User.id == id)
        result = await session.execute(stmt)
        user = result.scalar_one_or_none()

        if user is None:
            raise UserNotFoundError

        user.role = role
        await session.commit()
        await session.refresh(user)
        return user
