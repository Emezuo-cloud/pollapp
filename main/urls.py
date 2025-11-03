from django.urls import path
from . import views

urlpatterns = [
    path('', views.Home, name='Home'),
    path('detail/<int:id>/' ,views.detail, name='detail'),
    path('add/', views.add_question, name='add'),
    path('add/choices/', views.add_choices, name='add_choices'),
]
