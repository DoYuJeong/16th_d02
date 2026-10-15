from django.urls import path
from . import views

# /libraries/
# app 마다 url 이름이 겹칠 수 있어서 이름공간 지정
app_name='libraries'
urlpatterns = [
    path('recommend/',views.recommend, name='recommend'),
    path('bestseller/',views.best_seller, name='bestseller'),
]