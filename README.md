# 🌐 Портфолио Python-разработчика

Сайт-портфолио Владимира Привольнова — Python-разработчика.

## 🚀 Технологии этого сайта

- **Backend**: Python, Flask, Flask-Mail
- **Frontend**: HTML, Jinja2, Tailwind CSS, Lucide Icons
- **Безопасность**: python-dotenv, переменные окружения

## 🛠 Технологии проектов в портфолио

- **Telegram-боты**: Python, aiogram, Telegram Bot API
- **Магазин цветов**: Python, Django, aiogram, SQLite
- **Боты-напоминалки**: Python, aiogram, SQLite

## 📦 Установка

```bash
# Клонируйте репозиторий
git clone https://github.com/V-Priv/portfolio.git
cd portfolio

# Создайте виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Установите зависимости
pip install -r requirements.txt

# Создайте .env по образцу .env.example
cp .env.example .env
# Заполните .env своими данными

# Запустите
python app.py