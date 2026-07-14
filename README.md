# Kuserama English Vocabulary Bot

A Telegram bot for translating, saving and practising English vocabulary.

The bot gives each user a personal vocabulary database and helps review saved words through interactive quizzes.

## Features

- Automatic user registration by Telegram ID
- Translation of English words and phrases into Russian
- Personal vocabulary storage for each user
- Add custom word and translation pairs
- View saved vocabulary
- Random vocabulary quizzes
- Answer checking and instant feedback
- Reply keyboard for easy navigation
- SQLite database integration
- Environment-based token configuration

## Technology Stack

- Python
- pyTelegramBotAPI
- deep-translator
- SQLite
- python-dotenv
- Telegram Bot API

## Bot Commands and Actions

- `/start` — register and start the bot
- `/help` — display the main menu
- `🌐 Translate` — translate an English word or phrase
- `➕ Add word` — save a word and its translation
- `📚 My words` — display the personal vocabulary
- `🧠 Quiz` — practise random saved words
- `❌ Cancel` — cancel the current action

## Database

The application stores data in SQLite using the following tables:

- `users`
- `words`
- `personwords`

Each Telegram user has an individual vocabulary collection.

## Installation

Clone the repository:

```bash
git clone https://github.com/littlebitru/kuserama-english-bot.git
cd kuserama-english-bot
```

Create and activate a virtual environment.

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file from the example:

### Windows

```powershell
Copy-Item .env.example .env
```

### macOS / Linux

```bash
cp .env.example .env
```

Add your Telegram bot token:

```env
TELEGRAM_BOT_TOKEN=your_bot_token
```

Run the bot:

```bash
python bot.py
```

## Security

The Telegram token is stored in the `.env` file and must not be committed to GitHub.

The local SQLite database is also excluded from the repository.

## What I Practiced

- Telegram Bot API integration
- User state management
- External translation service integration
- SQLite database operations
- Environment variables and secret management
- Input validation
- Error handling
- Git and GitHub workflow

## Author

Anton Troshkin  
Junior Python Backend Developer
