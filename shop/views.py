from django.shortcuts import render
from django.http import HttpResponse

def new(request, count):
    return HttpResponse(f"""
        <h1>Количество новых продуктов: {count}</h1>
        <h2>Название функции: {new.__name__}</h2>
    """)

def top(request, count):
    return HttpResponse(f"""
        <h1>Количество популярных продуктов: {count}</h1>
        <h2>Название функции: {top.__name__}</h2>
    """)

def all(request, count):
    return HttpResponse(f"""
        <h1>Количество всех продуктов: {count}</h1>
        <h2>Название функции: {all.__name__}</h2>
    """)
