from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from freekassa import create_payment_link

BOT_TOKEN = "8178349969:AAEy-9upUwKXLnJ_YYEx6C8b2bz0lqe8bLk"

# старт
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💳 Оплатить", callback_data="pay")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Привет! Нажми кнопку, чтобы оплатить:", reply_markup=reply_markup)

# обработка кнопки
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "pay":
        order_id = query.from_user.id   # уникальный ID заказа = ID пользователя
        amount = 100.0                  # сумма оплаты (например 100 рублей)

        try:
            # ⚠️ обязательно передаём и order_id, и amount
            url = create_payment_link(order_id, amount)
            await query.message.reply_text(f"✅ Для оплаты перейди по ссылке:\n{url}")
        except Exception as e:
            await query.message.reply_text(f"❌ Ошибка при создании ссылки: {e}")


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    app.run_polling()

if __name__ == "__main__":
    main()
