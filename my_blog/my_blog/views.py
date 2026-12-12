import textwrap
from idlelib import browser

from django.http import HttpResponse
from django.shortcuts import render

MENU = {
    "Главная": "/",
    "О блоге": "/about/",
    "Публикации": "/posts/",
}

def main_page(request):
    title = "Мой блог"
    data = {"menu":MENU, "title":title}
    return render(request, "./index.html", context = data)

def about_page(request):
    title = "О блоге"
    data = {"menu": MENU, "title": title}
    return render(request, "./about.html", context = data)

def posts_page(request):
    title = "Публикации"
    data = {"menu": MENU, "title": title}
    return render(request, "./posts.html", context = data)
