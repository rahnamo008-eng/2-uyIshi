from telebot import TeleBot
from telebot.types import Message

BOT_TOKEN = "8695984135:AAE3FqAvInd4Mri-T5YOYPYzmUD9zznbYdY"
GROUP_ID =-1003923513607

bot = TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def start(message: Message):
    bot.send_message(message.chat.id, 'Assalomu alaykum! Botimizga xush kelibsiz.')


@bot.message_handler(commands=['help'])
def help(message: Message):
    bot.send_message(message.chat.id,
                     "Salom, sizga qanday yordam bera olaman!\nMuammo bo'lsa menga murojaat qiling: @Dasturchi_uzn1")


@bot.message_handler(commands=['about'])
def about(message: Message):
    bot.send_message(message.chat.id, "Bu bot Test sifatida yozildi.")


@bot.message_handler(commands=['info'])
def info(message: Message):
    user_info = f"Sizning ID: {message.from_user.id}\nIsmingiz: {message.from_user.first_name}"
    bot.send_message(message.chat.id, user_info)


@bot.message_handler(commands=['rules'])
def rules(message: Message):
    bot.send_message(message.chat.id, "Guruh qoidalari:\n1. Spam qilmang.\n2. Sokinlikni saqlang.")


@bot.message_handler(content_types=['text', 'photo', 'video', 'document', 'contact', 'audio', 'animation', 'sticker'])
def textga_javob(message: Message):
    chat_id = message.chat.id

    if message.chat.type == "private":
        bot.send_message(chat_id,
                         f"Xabar qabul qilindi!\nChat turi: {message.chat.type.upper()}\nContent turi: {message.content_type.upper()}")
        bot.copy_message(chat_id=GROUP_ID, from_chat_id=chat_id, message_id=message.message_id)
    else:
        bot.copy_message(chat_id, chat_id, message_id=message.message_id)


print("Bot muvaffaqiyatli ishga tushdi...")
bot.infinity_polling()