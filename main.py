import asyncio
import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# --- НАСТРОЙКИ ---
BOT_TOKEN = os.getenv("BOT_TOKEN", "8792980955:AAEERW4-eNwGc-833vnsHL098dUShb6ZSss")
WEBSITE_URL = "https://floripacco.ru/catalog"

# --- ТЕКСТЫ СООБЩЕНИЙ ---

WELCOME_MESSAGE = """
✨ *Добро пожаловать в Flori Pacco!* ✨

*Премиальная доставка цветов и цветочный консьерж-сервис*
Круглосуточно в Москве, МО и Дубае. 🏙️

*🌹 Наши преимущества:*
• 🚀 Срочная доставка за *30 минут*
• 🌍 Ежедневные поставки с лучших плантаций мира
• 🎁 *Цветочный консьерж*: от десертов до Louis Vuitton
• 🤝 Полная конфиденциальность и индивидуальный подход
• 📸 Фотоотчет перед доставкой на согласование
• 💎 Гарантия свежести *24 часа*

👇 *Нажмите на кнопку ниже, чтобы открыть наш магазин и оформить заказ*
"""

ABOUT_TEXT = """
🌸 *О сервисе Flori Pacco* 🌸

Основатель — *Дмитрий Аджалов*. Наша миссия — удовлетворить все пожелания клиента, обеспечить лучший сервис и превзойти ожидания.

*👑 Наши клиенты:*
Топ-менеджеры компаний (Ростех, X5 retail, Dr Web), госслужащие, владельцы бизнеса.

*🌺 Гарантия качества:*
Если при соблюдении условий хранения букет завянет в течение 2 дней, мы заменим его *БЕСПЛАТНО*.
"""

SERVICES_TEXT = """
🎁 *Цветочный консьерж — специальная услуга Flori Pacco*

Помимо букета, мы организуем:
• 🎉 Романтический вечер или поздравление (живая музыка, салют, оформление)
• ✈️ Встреча в аэропорту с цветами и помощь с багажом
• 📝 Любые персональные поручения (купить, заказать, отвезти)
• 📸 Подробный фотоотчет о вручении и реакции получателя
• 🔒 Полная конфиденциальность (ваше инкогнито соблюдается)

*Просто напишите нам, и мы воплотим любую идею!*
"""

DELIVERY_TEXT = """
🚚 *Доставка и оплата*

*Стоимость доставки:*
• В пределах МКАД: от *600₽*
• За МКАД: 800₽ + 50₽/км
• *Бесплатно* при заказе от 25 000₽ в пределах МКАД
• Круглосуточная доставка

*Способы оплаты:*
💳 Банковской картой
💵 Наличными курьеру
₿ Криптовалютой
📄 На расчетный счет юрлица

*🚗 Для особых случаев — доставка автомобилем бизнес и премиум-класса*
"""

CONTACT_TEXT = """
📞 *Связаться с нами*

Мы всегда рады новому диалогу!

• Telegram: @floripacco_bot
• Сайт: floripacco.ru
• Режим работы: круглосуточно, 24/7

Нажмите кнопку ниже, чтобы открыть сайт и связаться с нами любым удобным способом.
"""

# --- ФУНКЦИИ-ОБРАБОТЧИКИ ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Главное меню с кнопкой открытия мини-приложения"""
    keyboard = [
        [InlineKeyboardButton("🌸 ОТКРЫТЬ МАГАЗИН ЦВЕТОВ 🌸", web_app=WebAppInfo(url=WEBSITE_URL))],
        [
            InlineKeyboardButton("🎁 Услуги", callback_data="services"),
            InlineKeyboardButton("🚚 Доставка", callback_data="delivery")
        ],
        [
            InlineKeyboardButton("📞 Контакты", callback_data="contact"),
            InlineKeyboardButton("🌸 О нас", callback_data="about")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        WELCOME_MESSAGE,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка нажатий на кнопки меню"""
    query = update.callback_query
    await query.answer()

    if query.data == "about":
        text = ABOUT_TEXT
        keyboard = [[InlineKeyboardButton("◀️ Назад в меню", callback_data="main_menu")]]
        # Используем parse_mode='Markdown' для текста с форматированием
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))
        
    elif query.data == "services":
        text = SERVICES_TEXT
        keyboard = [[InlineKeyboardButton("◀️ Назад в меню", callback_data="main_menu")]]
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))
        
    elif query.data == "delivery":
        text = DELIVERY_TEXT
        keyboard = [[InlineKeyboardButton("◀️ Назад в меню", callback_data="main_menu")]]
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))
        
    elif query.data == "contact":
        text = CONTACT_TEXT
        keyboard = [
            [InlineKeyboardButton("🌐 Открыть сайт", web_app=WebAppInfo(url=WEBSITE_URL))],
            [InlineKeyboardButton("◀️ Назад в меню", callback_data="main_menu")]
        ]
        # Для контактов используем parse_mode=None или 'HTML', так как в тексте нет спецсимволов
        await query.edit_message_text(text, parse_mode=None, reply_markup=InlineKeyboardMarkup(keyboard))
        
    elif query.data == "main_menu":
        text = WELCOME_MESSAGE
        keyboard = [
            [InlineKeyboardButton("🌸 ОТКРЫТЬ МАГАЗИН ЦВЕТОВ 🌸", web_app=WebAppInfo(url=WEBSITE_URL))],
            [
                InlineKeyboardButton("🎁 Услуги", callback_data="services"),
                InlineKeyboardButton("🚚 Доставка", callback_data="delivery")
            ],
            [
                InlineKeyboardButton("📞 Контакты", callback_data="contact"),
                InlineKeyboardButton("🌸 О нас", callback_data="about")
            ]
        ]
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))

async def shop_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /shop для быстрого открытия магазина"""
    keyboard = [[InlineKeyboardButton("🌸 Открыть Flori Pacco", web_app=WebAppInfo(url=WEBSITE_URL))]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "🌸 *Нажмите на кнопку, чтобы открыть наш магазин и оформить заказ!*",
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /help"""
    help_text = """
🤖 *Помощь по боту Flori Pacco*

*Доступные команды:*
/start — Главное меню
/shop — Открыть магазин
/help — Эта справка

*Как сделать заказ:*
1️⃣ Нажмите кнопку *«Открыть магазин цветов»*
2️⃣ Выберите букет на нашем сайте
3️⃣ Оформите доставку — мы свяжемся с вами

*По вопросам консьерж-сервиса пишите:* @floripacco_bot

✨ *Мы работаем для вас 24/7!*
"""
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Ответ на неизвестные команды"""
    await update.message.reply_text(
        "❓ Неизвестная команда.\n"
        "Используйте /start для начала работы или /help для справки.",
        parse_mode='Markdown'
    )

# --- ЗАПУСК БОТА ---
def main():
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("shop", shop_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_callback))
    application.add_handler(MessageHandler(filters.COMMAND, unknown_command))

    print(f"🤖 Бот Flori Pacco запущен!")
    print(f"🔗 Сайт: {WEBSITE_URL}")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()