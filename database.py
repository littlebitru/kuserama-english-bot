import sqlite3
from pathlib import Path


class Database:
    """Работа с SQLite: пользователи, словарь и результаты повторения."""

    def __init__(self, path='words.sqlite3'):
        self.path = Path(path)
        self.connection = sqlite3.connect(self.path, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute('PRAGMA foreign_keys = ON')

    def initialize(self):
        schema = Path(__file__).with_name('schema.sql').read_text(encoding='utf-8')
        self.connection.executescript(schema)
        self.connection.commit()

    def register_user(self, telegram_id, username):
        self.connection.execute('INSERT OR IGNORE INTO users (id, username, password) VALUES (?, ?, ?)', (telegram_id, username or f'user_{telegram_id}', 'telegram-auth'))
        self.connection.commit()

    def add_word(self, user_id, word, translation, language='en'):
        word, translation = word.strip().lower(), translation.strip().lower()
        self.connection.execute('INSERT OR IGNORE INTO words (word, translation, language) VALUES (?, ?, ?)', (word, translation, language))
        row = self.connection.execute('SELECT id FROM words WHERE word=? AND translation=? AND language=?', (word, translation, language)).fetchone()
        self.connection.execute('INSERT OR IGNORE INTO personwords (user_id, word_id) VALUES (?, ?)', (user_id, row['id']))
        self.connection.commit()
        return row['id']

    def words_for_user(self, user_id):
        return self.connection.execute('''SELECT w.word, w.translation, w.language FROM words w
            JOIN personwords pw ON pw.word_id=w.id WHERE pw.user_id=? ORDER BY w.word''', (user_id,)).fetchall()

    def random_word(self, user_id):
        return self.connection.execute('''SELECT w.word, w.translation FROM words w JOIN personwords pw ON pw.word_id=w.id
            WHERE pw.user_id=? ORDER BY RANDOM() LIMIT 1''', (user_id,)).fetchone()
