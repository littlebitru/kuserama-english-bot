import os
from pathlib import Path
from dotenv import load_dotenv
import telebot
from telebot import types
from database import Database
from translator import translate_to_russian

load_dotenv()
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
if not TOKEN:
    raise RuntimeError('Добавьте TELEGRAM_BOT_TOKEN в файл .env (см. .env.example).')

bot = telebot.TeleBot(TOKEN)
db = Database(Path(__file__).with_name('words.sqlite3'))
db.initialize()
states = {}


def keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row('🌐 Перевести', '➕ Добавить слово')
    markup.row('📚 Мои слова', '🧠 Проверка')
    markup.row('❌ Отмена')
    return markup


def register(message):
    db.register_user(message.from_user.id, message.from_user.username)


def prompt_quiz(chat_id, user_id):
    word = db.random_word(user_id)
    if not word:
        bot.send_message(chat_id, 'Словарь пока пуст. Добавьте первое английское слово.', reply_markup=keyboard())
        return
    states[chat_id] = {'mode': 'quiz', 'word': word['word'], 'answer': word['translation']}
    bot.send_message(chat_id, f'Как переводится слово «{word["word"]}»?', reply_markup=keyboard())


@bot.message_handler(commands=['start', 'help'])
def start(message):
    register(message)
    bot.send_message(message.chat.id, 'Привет! Я помогу переводить английские слова и повторять их.\n\nВыберите действие кнопками ниже.', reply_markup=keyboard())


@bot.message_handler(func=lambda m: m.text == '🌐 Перевести')
def choose_translate(message):
    register(message); states[message.chat.id] = {'mode': 'translate'}
    bot.send_message(message.chat.id, 'Отправьте английское слово или фразу — переведу на русский.')


@bot.message_handler(func=lambda m: m.text == '➕ Добавить слово')
def choose_add(message):
    register(message); states[message.chat.id] = {'mode': 'add'}
    bot.send_message(message.chat.id, 'Пришлите слово и перевод через вертикальную черту.\nПример: `apple | яблоко`', parse_mode='Markdown')


@bot.message_handler(func=lambda m: m.text == '📚 Мои слова')
def my_words(message):
    register(message); words = db.words_for_user(message.from_user.id)
    if not words: return bot.send_message(message.chat.id, 'Ваш словарь пока пуст.', reply_markup=keyboard())
    lines = [f'• {row["word"]} — {row["translation"]}' for row in words]
    bot.send_message(message.chat.id, 'Ваш словарь:\n' + '\n'.join(lines), reply_markup=keyboard())


@bot.message_handler(func=lambda m: m.text == '🧠 Проверка')
def quiz(message):
    register(message); prompt_quiz(message.chat.id, message.from_user.id)


@bot.message_handler(func=lambda m: m.text == '❌ Отмена')
def cancel(message):
    states.pop(message.chat.id, None)
    bot.send_message(message.chat.id, 'Действие отменено.', reply_markup=keyboard())


@bot.message_handler(content_types=['text'])
def text_handler(message):
    register(message)
    state = states.get(message.chat.id)
    if not state:
        bot.send_message(message.chat.id, 'Выберите действие кнопками или отправьте /help.', reply_markup=keyboard())
        return
    if state['mode'] == 'translate':
        try:
            result = translate_to_russian(message.text.strip())
            bot.send_message(message.chat.id, f'🇬🇧 {message.text}\n🇷🇺 {result}', reply_markup=keyboard())
        except Exception:
            bot.send_message(message.chat.id, 'Не получилось перевести. Проверьте подключение к интернету и попробуйте ещё раз.')
        states.pop(message.chat.id, None)
    elif state['mode'] == 'add':
        if '|' not in message.text:
            bot.send_message(message.chat.id, 'Используйте формат: `word | перевод`', parse_mode='Markdown'); return
        word, translation = (part.strip() for part in message.text.split('|', 1))
        if not word or not translation:
            bot.send_message(message.chat.id, 'Слово и перевод не должны быть пустыми.'); return
        db.add_word(message.from_user.id, word, translation)
        states.pop(message.chat.id, None)
        bot.send_message(message.chat.id, f'Добавлено: {word} — {translation}', reply_markup=keyboard())
    elif state['mode'] == 'quiz':
        if message.text.strip().lower() == state['answer'].lower():
            bot.send_message(message.chat.id, 'Верно! ✅')
        else:
            bot.send_message(message.chat.id, f'Пока нет. Правильный ответ: {state["answer"]}.')
        prompt_quiz(message.chat.id, message.from_user.id)


if __name__ == '__main__':
    print('Бот запущен. Для остановки нажмите Ctrl+C.')
    bot.infinity_polling(skip_pending=True)
