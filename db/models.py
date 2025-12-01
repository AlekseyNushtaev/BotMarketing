from sqlalchemy import Column, Integer, String, DateTime, Boolean, BigInteger, ForeignKey, Text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, relationship

from bot import bot
from config import ADMIN_ID

# Настройка асинхронного подключения к SQLite3
DB_URL = "sqlite+aiosqlite:///db/database.db"
engine = create_async_engine(DB_URL)  # Асинхронный движок SQLAlchemy
Session = async_sessionmaker(expire_on_commit=False, bind=engine)  # Фабрика сессий


class Base(DeclarativeBase, AsyncAttrs):
    """Базовый класс для декларативных моделей с поддержкой асинхронных атрибутов"""
    pass


class User(Base):
    """Модель для хранения запросов на подписку"""
    __tablename__ = "user"

    user_id = Column(BigInteger, primary_key=True)  # ID пользователя Telegram
    username = Column(String, nullable=True)  # @username пользователя
    first_name = Column(String, nullable=True)  # Имя пользователя
    last_name = Column(String, nullable=True)  # Фамилия пользователя
    is_block = Column(Boolean, default=False)  # Флаг блокировки пользователя
    time_start = Column(DateTime, nullable=False)
    messages = Column(String, nullable=True)
    notification_1 = Column(Boolean, default=False)
    notification_2 = Column(Boolean, default=False)
    notification_3 = Column(Boolean, default=False)
    chanel = Column(String, nullable=True)
    chanel_value = Column(Integer, nullable=True)

    @classmethod
    async def get_or_create(cls, session, user_id, **kwargs):
        user = await session.get(cls, user_id)
        if not user:
            await bot.send_message(ADMIN_ID, f'Новый юзер {user_id}')
            user = cls(user_id=user_id, **kwargs)
            session.add(user)
            await session.commit()
        return user


async def create_tables():
    """Создает таблицы в базе данных"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
