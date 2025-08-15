# wifi_free_1_bot.py
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
import os
import logging

# تهيئة اللوج
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# خذ توكن البوت من متغير بيئي (لن تستخدم التوكن بحروف في الكود)
BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    logger.error("BOT_TOKEN غير مضبوط. عطِ المتغير البيئي BOT_TOKEN قبل التشغيل.")
    raise SystemExit("Set BOT_TOKEN environment variable and restart the bot.")

# ضع هنا ID حسابك (عشان توصلك الرسائل)
ADMIN_ID = 765256882

# نص الرسالة الموحدة التي ستظهر عند /start
START_MESSAGE = """مرحبا! ✨
📌 أرسل رقم كارت شحن فودافون بقيمة 30 جنيه
📌 أرسل رقم معرف الجهاز لتطبيق HTTP Injector
📌 أرسل رقم الهاتف
⏳ سيتم المراجعة وارسال الملف في خلال 24 ساعة.
"""

# /start — يرسل الرسالة للمستخدم
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(START_MESSAGE)

# أي رسالة نصية من المستخدم — تُرسَل لك (للأدمين) بنص مرتب ومع معلومات المرسل
async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text or "<لا يوجد نص>"
    username = f"@{user.username}" if user.username else user.full_name or "لا يوجد اسم"
    admin_message = (
        f"📩 بيانات واردة من {username} (ID: {user.id}):\n\n{text}"
    )

    # ارسال للأدمن (تأكد أنك فتحت البوت على حسابك مرة واحدة حتى يقبل الرسائل)
    try:
        await context.bot.send_message(chat_id=ADMIN_ID, text=admin_message, disable_notification=False)
        logger.info(f"Forwarded message from {user.id} to admin {ADMIN_ID}")
    except Exception as e:
        logger.exception("فشل ارسال الرسالة للأدمن:")

    # تأكيد للمستخدم
    await update.message.reply_text("✅ تم استلام بياناتك. سيتم المراجعة خلال 24 ساعة.")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_to_admin))

    logger.info("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()

