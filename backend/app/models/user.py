from datetime import datetime

from sqlalchemy import CheckConstraint, Index, String, Enum
from sqlalchemy.dialects import postgresql
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql.sqltypes import BigInteger

from app.base import Base
from app.models.character import Character
from backend.app.enums import user_role, user_status


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    login: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[user_status.UserStatus] = mapped_column(Enum(user_status.UserStatus))
    role: Mapped[user_role.UserRole] = mapped_column(Enum(user_role.UserRole))
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default="NOW()")

    character: Mapped["Character"] = relationship(
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "status IN ('active', 'blocked', 'deleted')",
            name="status_check",
        ),
        CheckConstraint(
            "role IN ('client', 'admin')",
            name="role_check",
        ),
        CheckConstraint(
            r"login ~ '^[a-zA-Z0-9_]{3,50}$'",
            name="login_check",
        ),
        Index("users_status_idx", "status", postgresql_where="status = 'active"),
    )
