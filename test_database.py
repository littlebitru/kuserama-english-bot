import tempfile
import unittest
from pathlib import Path
from database import Database


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db = Database(Path(self.temp_dir.name) / 'test.sqlite3')
        self.db.initialize()

    def tearDown(self):
        self.db.connection.close()
        self.temp_dir.cleanup()

    def test_user_can_save_and_get_words(self):
        self.db.register_user(123, 'anna')
        self.db.add_word(123, 'Apple', 'Яблоко')
        words = self.db.words_for_user(123)
        self.assertEqual(len(words), 1)
        self.assertEqual(words[0]['word'], 'apple')
        self.assertEqual(words[0]['translation'], 'яблоко')

    def test_random_word_belongs_to_user(self):
        self.db.register_user(1, 'anna')
        self.db.register_user(2, 'ivan')
        self.db.add_word(1, 'book', 'книга')
        self.db.add_word(2, 'cat', 'кот')
        self.assertEqual(self.db.random_word(1)['word'], 'book')
