from django.contrib import admin
from django.urls import path, include
from todo import views as todo
from shop import views as shop

shoppatterns = [
    path('<int:count>', shop.all),
    path('new/<int:count>', shop.new),
    path('top/<int:count>', shop.top),
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', todo.index),
    path('shop/', include(shoppatterns)),
]
