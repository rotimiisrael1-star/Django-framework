from django.urls import path
from . import views

# Defines a list of url pattern
urlpatterns = [
    path('', views.index),
    
]