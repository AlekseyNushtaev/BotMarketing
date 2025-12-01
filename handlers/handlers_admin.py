from datetime import datetime

import openpyxl
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message, FSInputFile
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from sqlalchemy import select

from bot import bot
from config import ADMIN_ID
from db.models import User, Session

router = Router()


class ReplyState(StatesGroup):
    waiting_for_reply = State()


@router.callback_query(F.data.startswith("reply_"))
async def start_reply(callback: CallbackQuery, state: FSMContext):
    user_id = callback.data.split("_")[1]
    await state.set_state(ReplyState.waiting_for_reply)
    await state.update_data(user_id=user_id)
    await callback.message.answer("✍️ Введите сообщение для пользователя:")


@router.message(ReplyState.waiting_for_reply)
async def send_reply(message: Message, state: FSMContext):
    data = await state.get_data()
    user_id = data['user_id']

    # Отправляем сообщение пользователю
    await bot.send_message(user_id, f"📨 Сообщение от разработчика:\n\n{message.text}")

    # Сохраняем в историю переписки
    async with Session() as session:
        user = await session.get(User, int(user_id))
        if user:
            new_message = f"\n---\nAdmin: {message.text}"
            user.messages = (user.messages or "") + new_message
            await session.commit()

    await message.answer("✅ Сообщение отправлено!")
    await state.clear()


@router.message(Command("export"))
async def export_users_to_excel(message: Message):
    # Проверяем, что команду вызвал администратор
    if message.from_user.id != ADMIN_ID:
        return

    async with Session() as session:
        # Получаем всех пользователей
        result = await session.execute(select(User))
        users = result.scalars().all()

        # Создаем новую книгу Excel
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Users"

        # Создаем заголовки
        headers = [
            "User ID", "Username", "First Name", "Last Name",
            "Blocked", "Registration Date", "Messages History",
            "Notification 1", "Notification 2", "Notification 3",
            "Channel", "Channel Value"
        ]

        for col, header in enumerate(headers, 1):
            ws.cell(row=1, column=col, value=header)

        # Заполняем данные
        for row, user in enumerate(users, 2):
            ws.cell(row=row, column=1, value=user.user_id)
            ws.cell(row=row, column=2, value=user.username)
            ws.cell(row=row, column=3, value=user.first_name)
            ws.cell(row=row, column=4, value=user.last_name)
            ws.cell(row=row, column=5, value="Да" if user.is_block else "Нет")
            ws.cell(row=row, column=6, value=user.time_start.strftime("%Y-%m-%d %H:%M:%S") if user.time_start else "")
            ws.cell(row=row, column=7, value=user.messages)
            ws.cell(row=row, column=8, value="Да" if user.notification_1 else "Нет")
            ws.cell(row=row, column=9, value="Да" if user.notification_2 else "Нет")
            ws.cell(row=row, column=10, value="Да" if user.notification_3 else "Нет")
            ws.cell(row=row, column=11, value=user.chanel)
            ws.cell(row=row, column=12, value=user.chanel_value)

        # Автоматически подгоняем ширину колонок
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = (max_length + 2)
            ws.column_dimensions[column_letter].width = adjusted_width

        # Сохраняем файл в буфе
        current_date = datetime.now().strftime("%Y-%m-%d")
        filename = f"users_export_{current_date}.xlsx"
        wb.save(filename)


        await message.answer_document(
            document=FSInputFile(filename),
            caption=f"📊 Экспорт пользователей\n"
                    f"✅ Всего пользователей: {len(users)}\n"
                    f"📅 Дата экспорта: {current_date}"
        )


@router.message(F.video, F.from_user.id.in_([ADMIN_ID]))
async def get_video(message: Message):
    print(message.video.file_id)

