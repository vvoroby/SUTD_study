# PythonProject (Django Hello Page)

A minimal Django project that serves a simple "Hello, VVOROBY!" page.

## Project Structure

PythonProject/
├── manage.py
├── requirements.txt
├── README.md
└── <app_name>/
    ├── __init__.py
    ├── view.py          # hello_page view
    ├── urls.py          # app URL configuration
    └── ...

## Requirements

- Python 3.x
- Django (see requirements.txt)

Install dependencies:

    pip install -r requirements.txt

## How It Works

- view.py defines hello_page, which returns an HTML response:

    from django.http import HttpResponse

    def hello_page(request):
        return HttpResponse("<H1>Hello, VVOROBY!</H1>")

- urls.py maps the root URL ('') to the hello_page view:

    from django.urls import path
    from .view import hello_page

    urlpatterns = [
        path('', hello_page),
    ]

- The project's main urls.py must include the app's URLs, e.g.:

    from django.urls import path, include

    urlpatterns = [
        path('', include('<app_name>.urls')),
    ]

## Running the Project

1. Apply migrations (first run only):

    python manage.py migrate

2. Start the development server:

    python manage.py runserver

3. Open http://127.0.0.1:8000/ in your browser — you should see:

    Hello, VVOROBY!

## requirements.txt

A minimal requirements.txt for this project:

    Django>=4.2,<5.0

(Adjust the version range to match the Django version you actually installed. You can generate the exact list with: pip freeze > requirements.txt)

## Notes

- <app_name> should be replaced with the real name of your Django app (the folder containing view.py and urls.py).
- view.py is non-standard naming — Django convention is usually views.py. Consider renaming it to views.py and updating the import to: from .views import hello_page