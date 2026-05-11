import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

# --- إعدادات أساسية ---
TOKEN = "8738292743:AAEedSkNJ7bWjiRN1UGv9-KEXr-pe0X3CpM"
ADMIN_ID = 123456789  # حط الـ ID بتاعك هنا (جيبه من @userinfobot)

bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- لوحة التحكم (Keyboards) ---
def main_menu():
    buttons = [
        [InlineKeyboardButton(text="🛠 صنع بوت خاص بك", callback_data="make_bot")],
        [InlineKeyboardButton(text="🛡 خدمات الحماية", callback_data="protection")],
        [InlineKeyboardButton(text="📩 تواصل مع الإدارة", callback_data="support")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

# --- الأوامر ---
@dp.message(CommandStart())
async def start_handler(message: types.Message):
    welcome_text = (
        f"مرحباً بك يا {message.from_user.full_name} في بوت جوليان الخارق!\n\n"
        "هنا يمكنك الحصول على خدمات الحماية أو طلب صنع بوتك الخاص مجاناً لفترة محدودة."
    )
    await message.answer(welcome_text, reply_markup=main_menu())

# --- نظام التواصل (Support) ---
@dp.callback_query(F.data == "support")
async def support_info(callback: types.CallbackQuery):
    await callback.message.answer("أرسل رسالتك الآن وسيقوم جوليان بالرد عليك في أقرب وقت.")

@dp.message(F.chat.type == "private", ~F.text.startswith('/'))
async def forward_to_admin(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        await bot.send_message(ADMIN_ID, f"📩 رسالة جديدة من: {message.from_user.id}\n\n{message.text}")
        await message.answer("✅ تم إرسال رسالتك للإدارة.")
    else:
        # نظام رد الأدمن: يبعت (ID الرسالة نص الرد)
        try:
            parts = message.text.split(" ", 1)
            user_id = parts[0]
            reply_text = parts[1]
            await bot.send_message(user_id, f"📫 رد من الإدارة:\n\n{reply_text}")
            await message.answer("🚀 تم إرسال الرد للمستخدم.")
        except:
            await message.answer("الرد يكون كالتالي: (ID النص)")

# --- نظام الحماية (Anti-Link/Spam) ---
@dp.message(F.chat.type.in_({"group", "supergroup"}))
async def protection_handler(message: types.Message):
    links = ["http://", "https://", "t.me/"]
    if any(link in message.text.lower() for link in links):
        await message.delete()
        await message.answer(f"⚠️ ممنوع إرسال الروابط يا {message.from_user.first_name}!")

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
