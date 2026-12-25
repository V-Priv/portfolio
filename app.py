import os
from flask import Flask, render_template, request, jsonify
from flask_mail import Mail, Message
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default-secret-key')
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.yandex.ru')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 465))
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')

if not app.config['MAIL_PASSWORD']:
    print('⚠️ ВНИМАНИЕ: MAIL_PASSWORD не найден в .env файле!')

mail = Mail(app)

SKILLS = [
    {'icon': 'terminal', 'name': 'Python', 'level': 'Advanced'},
    {'icon': 'bot', 'name': 'Telegram-боты', 'level': 'Advanced'},
    {'icon': 'globe', 'name': 'Web-разработка', 'level': 'Intermediate'},
    {'icon': 'git-branch', 'name': 'Git', 'level': 'Advanced'},
    {'icon': 'bar-chart-3', 'name': 'Анализ данных', 'level': 'Intermediate'},
    {'icon': 'brain', 'name': 'Нейросети', 'level': 'Learning'},
]

CERTIFICATES = [
    {
        'title': 'Программист на Python с нуля с помощью ChatGPT',
        'issuer': 'Университет Зерокодинг',
        'date': '27.05.2025',
        'number': '№ 201',
        'icon': 'award',
        'image': 'certificate-python.jpg',
    }
]

PROJECTS = [
        {
        'icon': 'droplets',
        'title': 'Бот-напоминалка о приёме воды',
        'status': 'Готов к использованию',
        'status_class': 'bg-green-500/20 text-green-400',
        'description': 'Telegram-бот, который напоминает пользователю пить воду в течение дня, помогая поддерживать водный баланс и здоровый образ жизни.',
        'features': [
            {'icon': 'clock', 'text': 'Напоминания через заданные интервалы времени'},
            {'icon': 'calculator', 'text': 'Расчёт суточной нормы воды по весу и активности'},
            {'icon': 'bar-chart-3', 'text': 'Статистика выпитой воды за день/неделю'},
            {'icon': 'settings', 'text': 'Гибкая настройка времени напоминаний'},
            {'icon': 'bell', 'text': 'Уведомления о достижении дневной цели'},
            {'icon': 'user', 'text': 'Индивидуальные параметры для каждого пользователя'},
        ],
        'tech': ['Python', 'Telegram Bot API', 'aiogram', 'SQLite'],
        'github': 'https://github.com/V-Priv/WaterReminderBot',
        'demo': 'https://t.me/DailyWaterdrink_bot',
        'screenshots': [
            'waterbot_1.jpg',
            'waterbot_2.jpg',
            'waterbot_3.jpg',
        ],
    },
{
        'icon': 'pill',
        'title': 'Бот "Расписание приёма витаминов"',
        'status': 'Устранение неполадок',
        'status_class': 'bg-green-500/20 text-green-400',
        'description': 'Telegram-бот, который помогает пользователю вовремя принимать необходимые витамины в зависимости от расписания.',
        'features': [
            {'icon': 'bell', 'text': 'Напоминания о приёме в разное время суток'},
            {'icon': 'calendar', 'text': 'Гибкое расписание: завтрак, обед, ужин'},
            {'icon': 'clock', 'text': 'Учёт времени начала и окончания приёма'},
            {'icon': 'user', 'text': 'Персонализированный подход к каждому пользователю'},
        ],
        'tech': ['Python', 'Telegram Bot API', 'aiogram'],
        'github': 'https://github.com/V-Priv/vitamin-bot',
        'demo': None,
        'screenshots': [],
    },
        {
        'icon': 'flower-2',
        'title': 'Сайт магазина цветов с Telegram-ботом',
        'status': 'В разработке',
        'status_class': 'bg-amber-500/20 text-amber-400',
        'description': 'Интернет-магазин по продаже цветов с полноценной интеграцией Telegram-бота для приёма и обработки заказов.',
        'features': [
            {'icon': 'shopping-bag', 'text': 'Каталог товаров с фото и описаниями'},
            {'icon': 'shopping-cart', 'text': 'Корзина и оформление заказа'},
            {'icon': 'send', 'text': 'Приём заказов через Telegram-бота'},
            {'icon': 'bell', 'text': 'Уведомления о статусе заказа'},
            {'icon': 'settings', 'text': 'Админ-панель для управления товарами'},
            {'icon': 'smartphone', 'text': 'Адаптивный дизайн для мобильных'},
        ],
        'tech': ['Python', 'Flask', 'aiogram', 'SQLite', 'Tailwind CSS'],
        'github': 'https://github.com/V-Priv/flower-shop',
        'demo': None,
        'screenshots': [],
    },
]


@app.route('/')
def index():
    return render_template('index.html', skills=SKILLS, certificates=CERTIFICATES, projects=PROJECTS)


@app.route('/send-message', methods=['POST'])
def send_message():
    try:
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()

        if not name or not email or not message:
            return jsonify({'success': False, 'error': 'Заполните все поля'}), 400

        msg = Message(
            subject=f'📩 Новое сообщение с сайта от {name}',
            recipients=[os.getenv('MAIL_USERNAME')],
            body=f'Имя: {name}\nEmail для ответа: {email}\n\nСообщение:\n{message}',
            reply_to=email
        )

        mail.send(msg)

        print(f'\n✅ ПИСЬМО УСПЕШНО ОТПРАВЛЕНО от {name} ({email})\n')

        return jsonify({'success': True, 'message': 'Сообщение отправлено!'})

    except Exception as e:
        print(f'\n❌ ОШИБКА ОТПРАВКИ: {e}\n')
        return jsonify({'success': False, 'error': 'Ошибка при отправке. Попробуйте позже.'}), 500


if __name__ == '__main__':
    app.run(debug=True)