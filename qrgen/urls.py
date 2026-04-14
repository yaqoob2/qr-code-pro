from django.urls import path
from . import views

app_name = 'qrgen'

urlpatterns = [
    path('', views.index, name='index'),
    path('result/<int:pk>/', views.result, name='result'),
]
