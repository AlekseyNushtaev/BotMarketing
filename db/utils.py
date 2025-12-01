from sqlalchemy import update

from bot import bot
from config import ADMIN_ID
from db.models import Session, User


async def update_user_blocked(user_id):
    async with Session() as session:
        try:
            stmt = update(User).where(User.user_id == user_id).values(is_block=True)
            await session.execute(stmt)
            await session.commit()
            await bot.send_message(ADMIN_ID, f'Юзер заблокировал бота {user_id}')
        except Exception as e:
            print(e)


async def update_user_unblocked(user_id):
    async with Session() as session:
        try:
            stmt = update(User).where(User.user_id == user_id).values(is_block=False)
            await session.execute(stmt)
            await session.commit()
            await bot.send_message(ADMIN_ID, f'Юзер разблокировал бота {user_id}')
        except Exception as e:
            print(e)
