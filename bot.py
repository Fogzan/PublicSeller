from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters, CallbackQueryHandler
from telegram.error import BadRequest
import os
from dotenv import load_dotenv
from pymongo import MongoClient, errors
from main import update_products_db

load_dotenv()

client = MongoClient("mongodb://mongodb:27017/")
db = client['db_ozon']
collection_warehouse = db["warehouse"]
collection_products_info = db['products_info']

def get_info_warehouse():
    result_db = collection_warehouse.find({})
    
    table = "\n"
    for item in result_db:
        table += f"{item['name']} - {item['quantity']}\n"
    # table = "<b>Складские остатки</b>\n\n"
    # table += "<code>"
    # table += "┌───────────────────────────────────────┬───────┐\n"
    # table += "│ Наименовавние                         │Остаток│\n"
    # table += "├───────────────────────────────────────┼───────┤\n"
    
    # for item in result_db:
    #     table += f"│{item['name'][0:39]:<39}│{item['quantity']:<7}|\n"
    
    # table += "└───────────────────────────────────────┴───────┘"
    # table += "</code>"

    return table

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    menu = [[InlineKeyboardButton("Остатки физического склада", callback_data="opt1")], 
            [InlineKeyboardButton("Наличие Fbs", callback_data="opt1")]]
    reply_markup = ReplyKeyboardMarkup(menu, resize_keyboard=True)
    await update.message.reply_text("Какая информаци вас интересует?", reply_markup=reply_markup)

async def handle_menu_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    if text == "Остатки физического склада":
        await show_stock_start(update, context)
    elif text == "Наличие Fbs":
        await show_fbs_start(update, context)
    else:
        await update.message.reply_text("Неизвестная команда")

async def show_stock_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    stock_data = get_info_warehouse()

    keyboard = [[InlineKeyboardButton("🔄 Обновить", callback_data="refresh_stock")]]
    await update.message.reply_text(f"Остатки на складе:\n{stock_data}", reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='HTML')

async def remaining_stock(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data in ("stock", "refresh_stock"):
        try:
            await show_stock(query, refresh=query.data == "refresh_stock")
        except BadRequest as e:
            if "Message is not modified" in str(e):
                await query.answer("Данные уже актуальны!")
            else:
                await query.answer("Произошла ошибка, попробуйте позже")
    elif query.data in ("fbs", "refresh_fbs"):
        try:
            await show_fbs(query, refresh=query.data == "refresh_fbs")
        except BadRequest as e:
            if "Message is not modified" in str(e):
                await query.answer("Данные уже актуальны!")
            else:
                await query.answer("Произошла ошибка, попробуйте позже")

async def show_stock(query, refresh=False):
    stock_data = get_info_warehouse()  
    
    keyboard = [[InlineKeyboardButton("🔄 Обновить", callback_data="refresh_stock")]]
    
    text = f"Остатки на складе:\n{stock_data}"
    text = f"✅ Данные обновлены\n\n{text}"
    
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='HTML')




def get_info_fbs():
    if not update_products_db():
        print("Failed to update products data")
    
    result_db = collection_products_info.find({"reserved_fbs": {"$gt": 0}}).sort("name_shop")
    current_shop = None
    table = ""
    if collection_products_info.count_documents({"reserved_fbs": {"$gt": 0}}) == 0:
        table += "<b>fbs не найдено</b>"
        return table
    
    for item in result_db:
        if current_shop != item["name_shop"]:
            current_shop = item["name_shop"]
            table += f"\n<b>Магазин: {item['name_shop']} </b>\n"
        table += f"{item['name']} - {item['reserved_fbs']}\n"
    # table = "<b>Складские остатки</b>\n\n"

    # for item in result_db:

    #     if item["name_shop"] != current_shop:
    #         if not(current_shop is None):
    #             table += "└───────────────────────────────────────────┴───┘"
    #             table += "</code>"

    #         table += f"\n<b>Магазин: {item['name_shop']} </b>\n"
    #         table += "<code>"
    #         table += "┌───────────────────────────────────────────┬───┐\n"
    #         table += "│ Наименовавние товара                      │fbs│\n"
    #         table += "├───────────────────────────────────────────┼───┤\n"
    
    #         current_shop = item["name_shop"]

    #     table += f"│{item['name'][0:43]:<43}│ {item['reserved_fbs']:<2}|\n"

    
    # table += "└───────────────────────────────────────────┴───┘"
    # table += "</code>"
            
    return table

async def show_fbs_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    fbs_data = get_info_fbs()

    keyboard = [[InlineKeyboardButton("🔄 Обновить", callback_data="refresh_fbs")]]
    await update.message.reply_text(f"Информация по fbs по всем магазинам:\n{fbs_data}", reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='HTML')

async def show_fbs(query, refresh=False):
    fbs_data = get_info_fbs()
    
    keyboard = [[InlineKeyboardButton("🔄 Обновить", callback_data="refresh_fbs")]]
    
    text = f"Информация по fbs по всем магазинам:\n{fbs_data}"
    text = f"✅ Данные обновлены\n\n{text}"
    
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='HTML')
