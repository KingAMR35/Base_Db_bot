from telebot import TeleBot
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from logic import *
from config import *

bot = TeleBot(TOKEN)


bot.set_my_commands(
    commands=[
        telebot.types.BotCommand("start", "Запускает бота🚀"),
        telebot.types.BotCommand("delete_restaurant", "Удаляет из таблицы выбранный вами ресторант"),
        telebot.types.BotCommand("add_restaurant", "Добавляет ресторант"),
    ])


    
    
@bot.message_handler(commands=['delete_restaurant'])
def delete_restaurant_handler(message):
    if manager.delete_restaurant(restaurant_name):
        bot.reply_to(message, f"Ресторан {restaurant_name} удален из базы данных.")
    else:
        bot.reply_to(message, f"Ресторан {restaurant_name} не найден.")
    
@bot.message_handler(commands=['add_restaurant'])
def add_restaurant_handler(restaurant_name, restaurant_address, restaurant_city, message):
    if manager.add_restaurant(restaurant_name):
         bot.reply_to(message,"Введите название ресторанта")
    if manager.add_restaurant(restaurant_address):
         bot.reply_to(message,'Введите название адреса')
    if manager.add_restaurant(restaurant_city):
         bot.reply_to(message,'Введите название города')

    

bot.polling(none_stop=True)