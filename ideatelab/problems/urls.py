from django.urls import path
from . import views

urlpatterns = [
    path('report/', views.report_problem, name='report_problem'),
    path('explore/', views.explore_problems, name='explore_problems'),
    path('<int:problem_id>/', views.problem_detail, name='problem_detail'),
]