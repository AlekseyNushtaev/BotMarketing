from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton, ChatMemberUpdated
from aiogram.filters import Command, ChatMemberUpdatedFilter, KICKED, MEMBER

from config import ADMIN_ID
from db.models import User, Session
from bot import bot
from db.utils import update_user_blocked, update_user_unblocked

router = Router()

welcome_text = '''
👋 Добрый день, меня зовут Алексей!

🤖 Я разработчик телеграмм ботов для:
• Управления каналом
• Монетизации контента  
• Увеличения вовлеченности подписчиков

💻 Пишу ботов на языке программирования Python
🔌 Интегрирую различные сервисы и API:
   - Google сервисы
   - Платежные системы
   - AI и нейросети
🌐 Для работы бота 24/7 разворачиваю их на хостинге

💼 Предлагаю разработать бота для Ваших проектов
📞 Мои контакты указаны на последней кнопке

👇 Ниже представлены мои кейсы, предлагаю ознакомиться:
'''

# Клавиатура для главного меню
main_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🤖 Боты для ведения каналов", callback_data="case_channel_bots")],
    [InlineKeyboardButton(text="💳 Интеграция оплаты в бота", callback_data="case_payment")],
    [InlineKeyboardButton(text="🧠 Интеграция AI в бота", callback_data="case_ai")],
    [InlineKeyboardButton(text="🕒 Работа бота 24/7", callback_data="case_24_7")],
    [InlineKeyboardButton(text="👤 Связаться со мной", url="https://t.me/AlekseiTGbot")]
])


@router.message(Command("start"))
async def start_handler(message: Message):
    if message.from_user.id != ADMIN_ID:
        async with Session() as session:
            user = await User.get_or_create(
                session,
                message.from_user.id,
                username=message.from_user.username,
                first_name=message.from_user.first_name,
                last_name=message.from_user.last_name,
                time_start=message.date
            )

    await message.answer(
        welcome_text,
        reply_markup=main_kb
    )


@router.callback_query(F.data == "back_to_main")
async def back_handler(callback: CallbackQuery):
    try:
        await callback.message.edit_text(
            welcome_text,
            reply_markup=main_kb
        )
    except:
        await callback.message.answer(
            welcome_text,
            reply_markup=main_kb
        )


@router.message(F.text, ~F.from_user.id.in_([ADMIN_ID]))
async def user_message_handler(message: Message):

    # Пересылаем сообщение админу
    forwarded = await bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)

    # Создаем клавиатуру с кнопкой "Ответить"
    reply_kb = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(
            text="✉️ Ответить",
            callback_data=f"reply_{message.from_user.id}"
        )
    ]])

    # Отправляем служебное сообщение
    await bot.send_message(
        ADMIN_ID,
        f"👤 Пользователь {message.from_user.id} отправил сообщение:",
        reply_to_message_id=forwarded.message_id,
        reply_markup=reply_kb
    )

    # Сохраняем в БД
    async with Session() as session:
        user = await session.get(User, message.from_user.id)
        if user:
            new_message = f"\n---\nUser: {message.text}"
            user.messages = (user.messages or "") + new_message
            await session.commit()


@router.callback_query(F.data == "case_24_7")
async def case_24_7_handler(callback: CallbackQuery):
    text = '''🕒 <b>Для бесперебойной работы бота в режиме 24/7</b> 🕒

⚡️ Разворачиваю на сервере в 2️⃣ вариантах:

📍 <b>1. На Вашем хостинге</b>
   • Вам необходимо будет предоставить IP и пароль от Вашего хостинга
   • Быстрая настройка и запуск
   • Полный контроль с вашей стороны

📍 <b>2. На моем хостинге</b>
   • Готовое решение "под ключ" 🔑
   • Полное техническое обслуживание
   • Гарантия стабильной работы
   • 💰 <i>Ежемесячная плата: 300 рублей</i>'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="back_to_main")]
    ])
    try:
        await callback.message.edit_text(
            text,
            reply_markup=back_kb,
            parse_mode="HTML"
        )
    except:
        await callback.message.answer(
            text,
            reply_markup=back_kb,
            parse_mode="HTML"
        )
    await callback.answer()


@router.callback_query(F.data == "case_ai")
async def case_ai_handler(callback: CallbackQuery):
    text = '''
🔗 <b>Интегрирую AI по API через российский сервис ProxyApi</b>

✅ <b>Преимущества этого сервиса:</b>
   • 🚀 Осуществляет доступ к ведущим мировым AI (OpenAI, Deepseek, Google) 
   • 🌐 Без использования VPN с Вашей стороны
   • 💳 Баланс можно пополнять с российских карт
   • ⚡️ Высокая скорость ответа

💸 <b>Стоимость услуг:</b>
   • Формирование одного текстового ответа (deepseek): 
     <i>0.05 - 0.15 руб</i> в зависимости от контекста
   • 🔄 Гибкая система тарификации

🎯 <b>Возможности интеграции:</b>
   • 💬 Умные чат-боты
   • 📝 Генерация контента
   • 🔍 Анализ данных'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="back_to_main")]
    ])
    try:
        await callback.message.edit_text(
            text,
            reply_markup=back_kb,
            parse_mode="HTML"
        )
    except:
        await callback.message.answer(
            text,
            reply_markup=back_kb,
            parse_mode="HTML"
        )
    await callback.answer()


# Добавьте этот код в handlers_user.py после существующих обработчиков

@router.callback_query(F.data == "case_payment")
async def case_payment_handler(callback: CallbackQuery):
    text = '''💳 <b>Интеграция оплаты в бота</b> 🛒

🚀 <b>Интегрирую оплату в различных сценариях:</b>
   • 🤖 Бот-магазин цифровых товаров
   • 📋 Бот платной подписки на канал  
   • 💝 Донаты на канал
   • 🔐 Платный доступ к контенту

💸 <b>Могу подключить 3 вида оплаты:</b>

1️⃣ <b>YooKassa</b> 
   • ✅ Подходит для самозанятых и ИП
   • 🏪 Помогу зарегистрировать личный кабинет и создать интернет-магазин
   • 🔄 Интегрирую оплату в боте различными способами:
     - 💳 С банковской карты
     - 📱 СберПей
     - 🪙 ЮMoney
     - 🏦 Интернет-банкинг

2️⃣ <b>Telegram Stars</b> ⭐
   • ⚡ Настрою оплату в звездах
   • 🔔 Уведомления об оплате
   • 📊 Статистика платежей

3️⃣ <b>Cryptobot</b> 🪙
   • 🔐 Помогу зарегистрировать приложение в Cryptobot API
   • ₿ Настрою платежи в криптовалюте
   • 📨 Уведомления о совершении транзакции
   • 🌍 Международные платежи

🛍️ <b>Ниже пример этих оплат в моем боте-магазине цифровых товаров:</b>'''

    # Создаем клавиатуру с URL-кнопкой и кнопкой "Назад"
    payment_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Бот-магазин", url="https://t.me/ForChanelShop_bot")],
        [InlineKeyboardButton(text="🔙 Назад", callback_data="back_to_main")]
    ])
    try:
        await callback.message.edit_text(
            text,
            reply_markup=payment_kb,
            parse_mode="HTML"
        )
    except:
        await callback.message.answer(
            text,
            reply_markup=payment_kb,
            parse_mode="HTML"
        )
    await callback.answer()


@router.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=KICKED))
async def user_blocked_bot(event: ChatMemberUpdated):
    await update_user_blocked(event.from_user.id)


@router.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=MEMBER))
async def user_unblocked_bot(event: ChatMemberUpdated):
    await update_user_unblocked(event.from_user.id)
