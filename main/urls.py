from django.urls import path
from . import views

urlpatterns = [
    path('', views.Home, name='Home'),
    path('detail/<int:id>/' ,views.detail, name='detail')
]
