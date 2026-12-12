from django.shortcuts import render
from django.utils import lorem_ipsum

MENU = {
    "Главная": "/",
    "Обо мне": "/about/",
}

POSTS = [
    {
        "id": 1,
        "title": "Первый пост",
        "text": lorem_ipsum.sentence(),
    },
    {
        "id": 2,
        "title": "Второй пост",
        "text": lorem_ipsum.sentence(),
    },
    {
        "id": 3,
        "title": "Третий пост",
        "text": lorem_ipsum.sentence(),
    },
    {
        "id": 4,
        "title": "Четвёртый пост",
        "text": lorem_ipsum.sentence(),
    },
    {
        "id": 5,
        "title": "Пятый пост",
        "text": lorem_ipsum.sentence(),
    },
]


def main_page(request):
    data = {
        "menu": MENU,
        "title": "Блог VVOROBY",
        "posts": POSTS,
        "intro": "Lorem ipsum dolor sit amet, consectetur adipisicing elit. Debitis dolore doloremque, error eum facere illo iste, molestiae nemo odit officiis optio pariatur quasi, quia quis reiciendis rem similique sint voluptas!",
    }
    return render(request, "index.html", context=data)


def about_page(request):
    data = {
        "menu": MENU,
        "title": "Обо мне",
        "intro": "Lorem ipsum dolor sit amet, consectetur adipisicing elit. Debitis dolore doloremque, error eum facere illo iste, molestiae nemo odit officiis optio pariatur quasi, quia quis reiciendis rem similique sint voluptas!",
    }
    return render(request, "about.html", context=data)


def post_page(request, id):
    post = next(p for p in POSTS if p["id"] == id)
    data = {
        "menu": MENU,
        "title": post["title"],
        "post": post,
    }
    return render(request, "post.html", context=data)