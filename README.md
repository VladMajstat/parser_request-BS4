# Parser BS4 (Django + BeautifulSoup)

Невеликий Django-проєкт для парсингу товарів та збереження даних у базу.

## Структура
- `braincom_project/` — Django-проєкт і застосунок `parser_app`
- `modules/` — скрипти для парсингу та запуску Django з зовнішньої папки
- `results/` — результати/експорти (за потреби)

## Встановлення
1) Створи та активуй venv:
```
python -m venv venv
venv\Scripts\activate
```

2) Встанови залежності:
```
pip install -r requirements.txt
```

## Налаштування БД
У `braincom_project/braincom_project/settings.py` використовується PostgreSQL.
Поточні параметри:
- DB: `parser`
- USER: `parser`
- PASSWORD: `parser`
- HOST: `localhost`
- PORT: `5432`

За потреби змінюй під свої.

## Міграції
```
cd braincom_project
python manage.py makemigrations
python manage.py migrate
```

## Запуск парсера
Скрипти в `modules/` запускають Django через `load_django.py`, тому їх можна виконувати
зовні папки проєкту.

```
python modules\1_get_info.py
```

## Примітки
- `load_django.py` вже містить шлях до `braincom_project`.
- Модель `Tool` знаходиться в `braincom_project/parser_app/models.py`.
