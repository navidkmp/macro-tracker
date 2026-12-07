from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('delete/<int:id>/', views.delete_consume, name='delete_consume'),
    path('foods/add/', views.add_food, name='add_food'),
    path('foods/<int:id>/delete/', views.delete_food, name='delete_food'),
]