"""
URL configuration for hpmanage project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from pharmacy import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('doctor/', views.doctor_list, name='doctor_list'),
    path('list', views.list_doctors, name='list_doctors'),
    path('patient/', views.patient_list, name='patient_list'),
    path('listp', views.list_patients, name='list_patients'),
    path('showp/', views.show_patients, name='show_patients'),
    path('showd/', views.show_doctors, name='show_doctors'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
