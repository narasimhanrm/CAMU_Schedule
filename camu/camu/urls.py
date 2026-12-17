"""
URL configuration for camu project.
"""
from django.contrib import admin
from django.urls import path
from schedule import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('schedule.html', views.home, name='schedule'),
]
