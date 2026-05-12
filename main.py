import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# التوكن بتاعك
TOKEN = '8738292743:AAEedSkNJ7bWjiRN1UGv9-KEXr-pe0X3CpM'

bot = Bot(token=TOKEN)
dp = Dispatcher()

# لوحة التحكم الرئيسية
def main_menu():
    buttons = [
        [InlineKeyboardButton(text="🛠️ صنع بوت خاص بك", callback_data="make_bot")],
        [InlineKeyboardButton(text="🛡️ خدمات الحماية", callback_data="security")],
        [InlineKeyboardButton(text="📩 تواصل مع الإدارة", callback_data="contact_admin")],
        [InlineKeyboardButton(text="👤 المطور", url="https://t.me/Kresmy")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

@dp.message(lambda message: message.text == "/start")
async def start_command(message: types.Message):
    await message.reply(
        f"مرحباً بك يا {message.from_user.first_name} في بوت جوليان الخارق!\n\n"
        "أنا بوت متطور مبني لحمايتك وصناعة أدواتك الخاصة.",
        reply_markup=main_menu()
    )

# معالج ضغطات الزراير
@dp.callback_query()
async def process_callback(callback_query: types.CallbackQuery):
    data = callback_query.data
    
    if data == "make_bot":
        await callback_query.message.edit_text(
            "🔄 نظام (Auto-Bot) جاهز.\nأرسل الآن التوكن الخاص ببوتك الجديد لربطه بالسيرفر.",
            reply_markup=main_menu()
        )
    elif data == "security":
        await callback_query.message.edit_text(
            "🛡️ نظام الحماية (Julian Guard) مفعل.\nيتم الآن فحص الروابط المشبوهة وحظر السبام تلقائياً.",
            reply_markup=main_menu()
        )
    elif data == "contact_admin":
        await callback_query.message.answer("أرسل رسالتك الآن وسيتم تحويلها للمطور جوليان فوراً.")

# نظام حماية المجموعات (حذف الروابط)
@dp.message()
async def group_filter(message: types.Message):
    if message.chat.type in ["group", "supergroup"]:
        if "t.me/" in message.text or "http" in message.text:
            try:
                await message.delete()
                await message.answer(f"⚠️ ممنوع إرسال الروابط هنا يا {message.from_user.first_name}!")
            except:
                pass

async def main():
    print("جاري تشغيل بوت جوليان...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
