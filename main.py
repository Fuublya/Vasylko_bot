import telebot
import random
import os

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

messages = []
counter = 0

names = ["Юліанна", "Аня", "Петро", "Саша", "Давид", "Назар", "Василь", "Василько"]

titles = [
    "легенда",
    "лох",
    "улюблений",
    "красива",
    "геній",
    "з великим майбутнім",
    "доброго ранку всім окрім"
]

special_phrases = [
    "Хто наступний напише повідомлення – лох",
    "Друзі, я вас звісно люблю, але телефон від повідомлень розривається",
    "Як завжди ця людина права",
    "Слава Україні!",
    "Зараз би ракету на Москву…"
]

emojis = ["6️⃣7️⃣", "🙇🏾‍♂️", "🫦", "💪🏻", "👼🏾", "❤️"]

def maybe_add_emoji(text):
    if random.random() < 0.25:
        return text + " " + random.choice(emojis)
    return text

def make_message():
    if random.random() < 0.15:
        return random.choice(special_phrases)

    if len(messages) < 5:
        return "я ще мовчу"

    return random.choice(messages[-100:])

def daily_message():
    name = random.choice(names)
    title = random.choice(titles)
    return f"{title} {name}"

@bot.message_handler(func=lambda m: True)
def handle(message):
    global counter

    if message.text:
        messages.append(message.text)

        if len(messages) > 100:
            messages.pop(0)

    counter += 1

    if counter >= random.randint(5, 10):
        msg = make_message()
        msg = maybe_add_emoji(msg)
        bot.send_message(message.chat.id, msg)
        counter = 0

bot.polling()
