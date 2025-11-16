from django.urls import path
from . import views

app_name = 'medics'

urlpatterns = [
    path('', views.doctor_list, name='doctor_list'),
    path('doctor/<int:pk>/', views.doctor_detail, name='doctor_detail'),
    path('doctor/add/', views.doctor_create, name='doctor_create'),
    path('doctor/<int:pk>/edit/', views.doctor_update, name='doctor_update'),
    path('doctor/<int:pk>/delete/', views.doctor_delete, name='doctor_delete'),
]
