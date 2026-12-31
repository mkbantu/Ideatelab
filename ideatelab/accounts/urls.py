from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path(
    'profile/edit/',
    views.edit_profile,
    name='edit_profile'
),
   path('profile/', views.my_profile, name='my_profile'),
   
]