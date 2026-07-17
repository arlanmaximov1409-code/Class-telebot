import telebot

bot = telebot.TeleBot(API_TOKEN)

class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

@bot.message_handler(commands=['info'])
def info(message):
    bot.reply_to(message, "Привет я простой бот сделанный на Питоне, могу выполнять базовые команды")

@bot.message_handler(commands=['car'])
def car(message):
    global mch
    a = message.text.split()
    mch = Car(a[1],a[2])
    bot.send_message(message.chat.id,'Экземпляр создан' )

@bot.message_handler(commands=['car.info'])
def car_info(message):
    bot.send_message(message.chat.id, f'Марка: {mch.brand}, Цвет: {mch.color}')

bot.infinity_polling()
