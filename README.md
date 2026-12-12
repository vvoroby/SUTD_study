# Блог VVOROBY

Учебное задание на Django — блог с главной страницей, страницей «Обо мне» и отдельными страницами постов. 

## Стек

- Python 3.14
- Django 6.1.4

## Структура проекта

PythonProject/
├── manage.py
├── requirements.txt
├── README.md
└── my_blog/
    ├── settings.py
    ├── urls.py
    ├── views.py
    ├── static/
    │   └── css/
    │       └── base.css
    └── templates/
        ├── base.html
        ├── index.html
        ├── about.html
        └── post.html

## Установка с нуля

1. Склонируйте репозиторий (или распакуйте архив с проектом):

   git clone <URL-репозитория>
   cd PythonProject

2. Создайте виртуальное окружение:

   python -m venv .venv

3. Активируйте окружение:

   Windows (PowerShell):
   .\.venv\Scripts\Activate.ps1

   Windows (cmd):
   .venv\Scripts\activate.bat

   Linux / macOS:
   source .venv/bin/activate

4. Установите зависимости:

   pip install -r requirements.txt

