from telegram import Update
import logging
from telegram import Update, ChatPermissions, BotCommand
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram.constants import ChatMemberStatus

# إعداد السجلات
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# التوكن الخاص بك
TOKEN = "8785926171:AAFtKcjwAXvT51eTa5YplbsWbeZQKRzolkY"

async def post_init(application):
    """تعريف قائمة الأوامر لتظهر في تلجرام"""
    commands = [
        BotCommand("start", "بدء تشغيل البوت"),
        BotCommand("help", "تعليمات الاستخدام"),
        BotCommand("activate", "تفعيل الحماية"),
        BotCommand("deactivate", "إيقاف الحماية"),
        BotCommand("warnings", "عرض التحذيرات"),
        BotCommand("mute", "كتم عضو (بالرد عليه)"),
        BotCommand("unmute", "إلغاء كتم (بالرد عليه)"),
        BotCommand("ban", "حظر عضو (بالرد عليه)"),
        BotCommand("unban", "إلغاء الحظر"),
        BotCommand("stats", "إحصائيات المجموعة")
    ]
    await application.bot.set_my_commands(commands)

async def is_admin(update: Update):
    if update.effective_chat.type == "private": return True
    member = await update.effective_chat.get_member(update.effective_user.id)
    return member.status in [ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🛡️ أهلاً بك! بوت Reem للحماية يعمل الآن.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("طريقة الاستخدام: للـ (Ban/Mute) رد على رسالة الشخص واكتب الأمر.")

async def ban(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update): return
    if update.message.reply_to_message:
        user = update.message.reply_to_message.from_user
        await context.bot.ban_chat_member(update.effective_chat.id, user.id)
        await update.message.reply_text(f"🚫 تم حظر {user.first_name}")

async def mute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update): return
    if update.message.reply_to_message:
        user = update.message.reply_to_message.from_user
        await context.bot.restrict_chat_member(update.effective_chat.id, user.id, permissions=ChatPermissions(can_send_messages=False))
        await update.message.reply_text(f"🔇 تم كتم {user.first_name}")

async def unmute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update): return
    if update.message.reply_to_message:
        user = update.message.reply_to_message.from_user
        await context.bot.restrict_chat_member(update.effective_chat.id, user.id, permissions=ChatPermissions(can_send_messages=True))
        await update.message.reply_text(f"🔊 تم إلغاء كتم {user.first_name}")

async def activate(update: Update, context: ContextTypes.DEFAULT_TYPE): await update.message.reply_text("✅ تم تفعيل الحماية.")
async def deactivate(update: Update, context: ContextTypes.DEFAULT_TYPE): await update.message.reply_text("⚠️ تم إيقاف الحماية.")
async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    count = await update.effective_chat.get_member_count()
    await update.message.reply_text(f"📊 عدد الأعضاء: {count}")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).post_init(post_init).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(CommandHandler('ban', ban))
    application.add_handler(CommandHandler('mute', mute))
    application.add_handler(CommandHandler('unmute', unmute))
    application.add_handler(CommandHandler('activate', activate))
    application.add_handler(CommandHandler('deactivate', deactivate))
    application.add_handler(CommandHandler('stats', stats))
    application.run_polling()
    