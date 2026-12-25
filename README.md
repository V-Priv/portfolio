# 🌐 Портфолио Python-разработчика

Сайт-портфолио Владимира Привольнова — Python-разработчика.

## 🚀 Технологии

- **Backend**: Python, Flask, Django
- **Frontend**: HTML, Tailwind CSS, Lucide Icons
- **Email**: Flask-Mail, SMTP Яндекс
- **Деплой**: Nginx, Gunicorn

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