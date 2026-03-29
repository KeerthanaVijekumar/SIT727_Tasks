from django.urls import path
from . import views

urlpatterns = [
    path('', views.walker_list, name='walker_list'),
]