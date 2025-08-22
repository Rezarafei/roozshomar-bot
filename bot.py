from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from datetime import datetime

TOKEN = "8466054769:AAFvYnYsbrYYCkFTM3-AlT4V7z7SGZ-G0pA"

# تاریخ‌های مهم (همه برای سال ۱۴۰۵)
KONKUR = datetime(2026, 7, 5, 0, 0)         # ۵ تیر ۱۴۰۵
EXAM1 = datetime(2026, 12, 22, 0, 0)        # ۱ دی ۱۴۰۵
EXAM2 = datetime(2026, 5, 22, 0, 0)         # ۱ خرداد ۱۴۰۵
NOROOZ = datetime(2026, 3, 21, 0, 0)        # ۱ فروردین ۱۴۰۵
RAMADAN = datetime(2026, 3, 27, 0, 0)       # ماه رمضان ۱۴۰۵

def time_left(target):
    now = datetime.now()
    delta = target - now
    days = delta.days
    hours = delta.seconds // 3600
    if delta.total_seconds() < 0:
        return "تموم شده!"
    return f"{days} روز و {hours} ساعت"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! دستور /days رو بزن تا روزشمارها رو ببینی.")

async def days(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        f"🎯 تا کنکور: {time_left(KONKUR)}\n"
        f"📚 تا امتحانات نوبت اول: {time_left(EXAM1)}\n"
        f"📖 تا امتحانات نوبت دوم: {time_left(EXAM2)}\n"
        f"🌸 تا عید نوروز: {time_left(NOROOZ)}\n"
        f"🌙 تا ماه رمضان: {time_left(RAMADAN)}"
    )
    await update.message.reply_text(msg)

if name == 'main':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("days", days))
    app.run_polling()
