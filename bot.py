import telebot
from config import TOKEN
import books

PATH = "books.json"
BOOKS = books.load_books(PATH)                      # load при старте процесса
NEXT_ID = max([b.id for b in BOOKS], default=0) + 1

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Привет! Я бот-библиотека. /help — команды.")

@bot.message_handler(commands=["help"])
def help_cmd(message):
    bot.reply_to(message, "/add название | автор | год\n/list\n/done id\n/delete id\n/search автор\n/stats")

@bot.message_handler(commands=["add"])
def add_cmd(message):
    global NEXT_ID
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        bot.reply_to(message, "Формат: /add название | автор | год")
        return
    fields = [p.strip() for p in parts[1].split("|")]
    if len(fields) != 3:
        bot.reply_to(message, "Формат: /add название | автор | год")
        return
    title, author, year_s = fields
    try:
        year = int(year_s)
    except ValueError:
        bot.reply_to(message, "Год должен быть числом")
        return
    NEXT_ID = books.add_book(BOOKS, title=title, author_book=author, year=year, next_id=NEXT_ID)
    books.save_books(BOOKS, PATH)          # save ПОСЛЕ мутации, не «при выходе»
    bot.reply_to(message, "Добавлено: " + BOOKS[-1].line())

@bot.message_handler(commands=["done"])
def done_cmd(message):
    parts = message.text.split()
    if len(parts) != 2:
        bot.reply_to(message, "Формат: /done id")
        return
    try:
        book_id = int(parts[1])
    except ValueError:
        bot.reply_to(message, "Это не число")
        return
    if books.mark_read(BOOKS, book_id):
        books.save_books(BOOKS, PATH)
        bot.reply_to(message, "Отмечено")
    else:
        bot.reply_to(message, "Книга не найдена")

@bot.message_handler(commands=["list"])
def list_cmd(message):
    if len(BOOKS) == 0:
        bot.reply_to(message, "Книг нет")
        return
    bot.reply_to(message, "\n".join(b.line() for b in BOOKS))

@bot.message_handler(commands=["delete"])
def delete_cmd(message):
    parts = message.text.split()          # ['/delete', '3']
    if len(parts) != 2:
        bot.reply_to(message, "Формат: /delete id")
        return
    try:
        book_id = int(parts[1])
    except ValueError:
        bot.reply_to(message, "Это не число")
        return
    if books.delete_book(BOOKS, book_id):
        books.save_books(BOOKS, PATH)     # мутация → save
        bot.reply_to(message, "Удалено")
    else:
        bot.reply_to(message, "Книга не найдена")

@bot.message_handler(commands=["search"])
def search_cmd(message):
    parts = message.text.split(maxsplit=1)   # ['/search', 'булгаков мастер']
    if len(parts) < 2:
        bot.reply_to(message, "Формат: /search автор или часть имени")
        return
    found = books.search_by_author(BOOKS, parts[1])
    if len(found) == 0:
        bot.reply_to(message, "Ничего не найдено")
        return
    bot.reply_to(message, "\n".join(b.line() for b in found))

@bot.message_handler(commands=["stats"])
def stats_cmd(message):
    bot.reply_to(message, books.stats_line(BOOKS))

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()