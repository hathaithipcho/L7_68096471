from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('about/', views.about),
    path('form/', views.form, name='form'),   # ตั้งชื่อ form
    path('contact/', views.contact),
]