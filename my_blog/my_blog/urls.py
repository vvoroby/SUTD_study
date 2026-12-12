from django.contrib import admin
from django.urls import path
from .views import main_page, about_page, post_page

urlpatterns = [
    path('', main_page, name='main'),
    path('about/', about_page, name='about'),
    path('posts/<int:id>/', post_page, name='post'),
]