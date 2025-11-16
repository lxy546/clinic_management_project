from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('', views.appointment_list, name='appointment_list'),
    path('book/<int:doctor_id>/', views.appointment_create, name='appointment_create'),
    path('update/<int:pk>/', views.appointment_update, name='appointment_update'),
]
