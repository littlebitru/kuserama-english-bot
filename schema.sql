CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL,
    password TEXT NOT NULL DEFAULT 'telegram-auth'
);
CREATE TABLE IF NOT EXISTS words (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    word TEXT NOT NULL,
    translation TEXT NOT NULL,
    language TEXT NOT NULL DEFAULT 'en',
    UNIQUE(word, translation, language)
);
CREATE TABLE IF NOT EXISTS personwords (
    user_id INTEGER NOT NULL,
    word_id INTEGER NOT NULL,
    PRIMARY KEY(user_id, word_id),
    FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY(word_id) REFERENCES words(id) ON DELETE CASCADE
);
