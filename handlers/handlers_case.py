from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from video import video_dct

router = Router()


@router.callback_query(F.data.startswith("case_channel_bots"))
async def case_channel_bots_handler(callback: CallbackQuery):
    text = '''🤖 <b>Боты для ведения каналов</b> 📢
    
🎯 <b>Могу предложить Вам несколько вариантов сотрудничества:</b>

1️⃣ <b>Боты, которые показаны в кейсе</b> 
   • 🛠️ Готовые решения
   • ⚡ Быстрый запуск

2️⃣ <b>Разработать кастомного бота под Ваши нужды</b>
   • 💡 Уникальный функционал
   • 🔄 Интеграция с вашими сервисами

3️⃣ <b>Объединить несколько ботов в одного</b>
   • 🔗 Например: предложку с рассылкой
   • 🧩 Модульная архитектура

💸 <b>Условия оплаты:</b>
   • 💰 Оплата за работу после разработки и небольшого тестирования
   • 📅 Если проект большой - разбиваем на спринты
'''

    # Создаем клавиатуру с кнопками ботов и "Назад"
    channel_bots_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📃 Бот для сбора информации о подписчиках", callback_data="bot_subscriber_info")],
        [InlineKeyboardButton(text="🔐 Бот для приема в закрытый канал", callback_data="bot_private_channel")],
        [InlineKeyboardButton(text="💳 Бот для оплаты подписки в закрытый канал",
                              callback_data="bot_paid_subscription")],
        [InlineKeyboardButton(text="⏰ Бот для отложенного постинга", callback_data="bot_scheduled_posts")],
        [InlineKeyboardButton(text="📥 Бот предложка", callback_data="bot_suggestions")],
        [InlineKeyboardButton(text="📞 Бот обратной связи", callback_data="bot_feedback")],
        [InlineKeyboardButton(text="🔄 Боты воронки (для прогрева и продажи)", callback_data="bot_funnels")],
        [InlineKeyboardButton(text="🔙 Назад", callback_data="back_to_main")]
    ])
    if 'del' in callback.data:
        try:
            await callback.message.delete()
        except:
            pass
    try:
        await callback.message.edit_text(
            text,
            reply_markup=channel_bots_kb,
            parse_mode="HTML"
        )
    except:
        await callback.message.answer(
            text,
            reply_markup=channel_bots_kb,
            parse_mode="HTML"
        )
    await callback.answer()


@router.callback_query(F.data == "bot_subscriber_info")
async def bot_subscriber_info_handler(callback: CallbackQuery):
    try:
        # Удаляем предыдущее сообщение
        await callback.message.delete()
    except Exception as e:
        print(f"Ошибка при удалении сообщения: {e}")

    caption = '''📊 <b>Бот для сбора информации о подписчиках</b> 👥

🎯 <b>Основная функция:</b>
   • Сбор ценной информации о целевой аудитории канала
   • Создание базы данных подписчиков с их предпочтениями
   • Сегментация аудитории по различным критериям

✅ <b>Преимущества:</b>
   • 📈 Глубокое понимание вашей аудитории
   • 🎯 Точные таргетированные рассылки
   • 💰 Повышение конверсии за счет персонализации
   • 🔄 Автоматизация сбора и анализа данных

🚀 <b>Возможности использования:</b>
   • 📣 Персонализированные рассылки в личку через бота
   • 🎁 Таргетированные предложения и акции
   • 🗳️ Проведение опросов и исследований

💡 <b>Результат:</b>
   Бот поможет превратить анонимных подписчиков в понимаемую целевую аудиторию с измеримыми характеристиками и предпочтениями!'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="case_channel_bots_del")]
    ])

    await callback.message.answer_video(
        video=video_dct["bot_subscriber_info"],
        caption=caption,
        reply_markup=back_kb,
        parse_mode="HTML"
    )
    await callback.answer()


# Добавьте этот код в handlers_case.py после существующих обработчиков

@router.callback_query(F.data == "bot_paid_subscription")
async def bot_paid_subscription_handler(callback: CallbackQuery):
    try:
        # Удаляем предыдущее сообщение
        await callback.message.delete()
    except Exception as e:
        print(f"Ошибка при удалении сообщения: {e}")

    caption = '''💳 <b>Бот для оплаты подписки в закрытый канал</b> 🔐

🔄 <b>Как это работает:</b>
   • 👤 Пользователь подает заявку на вступление в канал
   • 🤖 Бот отправляет приветственное сообщение с предложением оплатить подписку
   • 💳 После успешной оплаты бот автоматически принимает заявку
   • ⏰ За 24 часа до окончания подписки бот напоминает о продлении
   • 🚫 Если подписка не продлена - бот исключает пользователя из канала

✅ <b>Преимущества:</b>
   • ⚡ Полная автоматизация процесса монетизации
   • 🔄 Автоматические напоминания о продлении подписки
   • 📊 База данных платящих подписчиков для таргетированных рассылок
   • 🎯 Гибкая система тарифов и периодов подписки

🚀 <b>Дополнительные возможности:</b>
   • 📝 Настройка разных тарифных планов
   • 🎁 Промокоды и скидки для новых пользователей
   • 🔔 Уведомления о новых оплатах

💡 <b>Результат:</b>
   Бот станет вашим надежным финансовым менеджером, автоматизируя процесс монетизации закрытого канала и обеспечивая стабильный пассивный доход! 💸✨'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="case_channel_bots_del")]
    ])

    await callback.message.answer_video(
        video=video_dct["bot_paid_subscription"],  # Замените на соответствующий video_id когда будет готово
        caption=caption,
        reply_markup=back_kb,
        parse_mode="HTML"
    )
    await callback.answer()


# Добавьте этот код в handlers_case.py после существующих обработчиков

@router.callback_query(F.data == "bot_private_channel")
async def bot_private_channel_handler(callback: CallbackQuery):
    try:
        # Удаляем предыдущее сообщение
        await callback.message.delete()
    except Exception as e:
        print(f"Ошибка при удалении сообщения: {e}")

    caption = '''🔐 <b>Бот для приема в закрытый канал</b> 👥

🎯 <b>Основная функция:</b>
   • 🤖 Автоматическое принятие заявок в закрытый канал
   • 👋 Персонализированное приветственное сообщение для новых подписчиков
   • 📊 Формирование базы данных подписчиков для последующих рассылок

✅ <b>Преимущества:</b>
   • ⚡ Мгновенное принятие подписчиков 24/7
   • 📊 Статистика по новым участникам
   • 💰 Экономия времени на ручной прием заявок

🚀 <b>Дополнительные возможности:</b>
   • 📝 Настройка кастомных приветственных сообщений
   • 🎁 Возможность отправки промо-материалов
   • 🛡 Защита от спам-ботов

💡 <b>Результат:</b>
   Бот станет вашим надежным помощником в модерации закрытого канала и позволит легко масштабировать аудиторию с персональным подходом к каждому подписчику! ✨'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="case_channel_bots_del")]
    ])

    await callback.message.answer_video(
        video=video_dct["bot_private_channel"],  # Замените на соответствующий video_id когда будет готово
        caption=caption,
        reply_markup=back_kb,
        parse_mode="HTML"
    )
    await callback.answer()


# Добавьте этот код в handlers_case.py после существующих обработчиков

@router.callback_query(F.data == "bot_scheduled_posts")
async def bot_scheduled_posts_handler(callback: CallbackQuery):
    try:
        # Удаляем предыдущее сообщение
        await callback.message.delete()
    except Exception as e:
        print(f"Ошибка при удалении сообщения: {e}")

    caption = '''⏰ <b>Бот для отложенного постинга</b> 📢

🎯 <b>Основная функция:</b>
   • 📝 Создание и планирование публикаций для вашего канала
   • 🎨 Поддержка всех форматов контента (текст, фото, видео, кружки)
   • 🔗 Добавление кнопок-ссылок к постам
   • 👁‍🗨 Предварительный просмотр перед отправкой

🔄 <b>Как это работает:</b>
   • ✍️ Вы создаете пост прямо в боте - пишете текст, добавляете медиа
   • 🖼 Настраиваете оформление (формат, кнопки, прикрепление)
   • 👀 Проверяете пост в режиме предпросмотра
   • ⏰ Выбираете время публикации или отправляете сразу
   • ✅ Бот автоматически публикует пост в указанное время

✅ <b>Преимущества:</b>
   • ⏱ Экономия времени за счет планирования публикаций
   • 🚀 Подготовка контента заранее в удобное время
   • 🌙 Публикация в оптимальное время для вашей аудитории

💡 <b>Результат:</b>
   Бот станет вашим личным контент-менеджером, позволяя планировать публикации, поддерживать регулярный выход контента и экономить время на управлении каналом! 🚀✨'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="case_channel_bots_del")]
    ])

    await callback.message.answer_video(
        video=video_dct["bot_scheduled_posts"],  # Замените на соответствующий video_id когда будет готово
        caption=caption,
        reply_markup=back_kb,
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "bot_suggestions")
async def bot_suggestions_handler(callback: CallbackQuery):
    try:
        # Удаляем предыдущее сообщение
        await callback.message.delete()
    except Exception as e:
        print(f"Ошибка при удалении сообщения: {e}")

    caption = '''📥 <b>Бот-предложка для вашего канала</b> 💬

🎯 <b>Основная функция:</b>
   • 📩 Прием новостей и контента от подписчиков
   • 🔄 Автоматическая пересылка предложений администратору

🔄 <b>Как это работает:</b>
   • 📋 Бот создает визуально привлекательный пост для канала с кнопкой "Предложить новость"
   • 🔝 Кнопка-ссылка на бота красиво отображается в верхней части поста в канале
   • 👥 Подписчики нажимают кнопку и отправляют свои новости прямо в бота
   • 📨 Бот автоматически пересылает все предложения вам для модерации
   • ✅ Вы выбираете какие предложения опубликовать в канале

🚀 <b>Дополнительные возможности:</b>
   • 👥 Назначение нескольких модераторов (пересылка в канал модераторов)

💡 <b>Результат:</b>
   Бот станет вашим надежным помощником по сбору контента, обеспечивая постоянный поток свежих идей от вашей аудитории и укрепляя комьюнити вокруг канала! 🌟✨'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="case_channel_bots_del")]
    ])

    await callback.message.answer_video(
        video=video_dct["bot_subscriber_info"],  # Замените на соответствующий video_id когда будет готово
        caption=caption,
        reply_markup=back_kb,
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "bot_feedback")
async def bot_feedback_handler(callback: CallbackQuery):
    try:
        # Удаляем предыдущее сообщение
        await callback.message.delete()
    except Exception as e:
        print(f"Ошибка при удалении сообщения: {e}")

    caption = '''📞 <b>Бот обратной связи для вашего канала</b> 💬

🎯 <b>Основная функция:</b>
   • ❓ Прием вопросов и обращений от подписчиков
   • 🔄 Автоматическая пересылка сообщений модераторам с кнопкой "Ответить"

🔄 <b>Как это работает:</b>
   • 📋 Бот создает визуально привлекательный пост для канала с кнопкой "Задать вопрос"
   • 🔝 Кнопка-ссылка на бота красиво отображается в верхней части поста в канале
   • 👥 Подписчики нажимают кнопку и задают вопросы прямо в боте
   • 📨 Бот автоматически пересылает все вопросы администраторам или в канал модераторов
   • ✉️ Каждое сообщение сопровождается кнопкой "Ответить" для быстрой коммуникации
   • 💬 Модераторы отвечают на вопросы одним нажатием кнопки

💡 <b>Результат:</b>
   Бот станет вашим центром поддержки, обеспечивая быструю и качественную коммуникацию с подписчиками и повышая уровень доверия к вашему каналу! 🌟✨'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="case_channel_bots_del")]
    ])

    await callback.message.answer_video(
        video=video_dct["bot_feedback"],  # Замените на соответствующий video_id когда будет готово
        caption=caption,
        reply_markup=back_kb,
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "bot_funnels")
async def bot_funnels_handler(callback: CallbackQuery):
    text = '''🔄 <b>Боты-воронки для прогрева и продажи</b> 🚀

🎯 <b>Основная функция:</b>
   • 📊 Создание автоматизированных воронок продаж для вашего контента
   • 💰 Монетизация аудитории через марафоны, курсы и платный контент

🔄 <b>Типы воронок которые я разрабатываю:</b>
   • 🏃‍♂️ <b>Марафоны</b> - пошаговые программы с ежедневными заданиями
   • 📚 <b>Онлайн-курсы</b> - структурированное обучение с модулями
   • 🔐 <b>Платный контент</b> - премиум материалы для подписчиков
   • 🎯 <b>Продающие воронки</b> - автоматизация процесса продаж

✅ <b>Преимущества ботов-воронок:</b>
   • 💸 <b>Пассивный доход</b> - автоматизация продаж 24/7
   • 🔄 <b>Автоматизация</b> - последовательная выдача контента по таймеру
   • 📊 <b>Аналитика</b> - отслеживание прогресса и конверсии на каждом этапе
   • 🛒 <b>Интеграция оплат</b> - подключение всех популярных платежных систем

🚀 <b>Ключевые возможности:</b>
   • 🎯 Прогрев аудитории перед продажей
   • 📝 Автоматическая выдача уроков и заданий
   • 💰 Прием платежей за участие и контент
   • 📊 Сбор и анализ данных об участниках
   • 🔔 Напоминания и мотивационные сообщения

💡 <b>Результат:</b>
   Бот-воронка станет вашим надежным партнером в монетизации экспертизы, автоматизируя процессы продаж и обучения, обеспечивая стабильный доход и масштабирование вашего бизнеса! 💰✨
'''

    # Создаем клавиатуру с кнопкой "Назад"
    back_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="case_channel_bots")]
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
