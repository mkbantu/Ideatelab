from django.urls import path
from . import views

urlpatterns = [
    path('report/', views.report_problem, name='report_problem'),
]