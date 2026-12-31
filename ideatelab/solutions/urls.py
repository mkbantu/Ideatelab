from django.urls import path
from . import views

urlpatterns = [
    path(
        'create/<int:problem_id>/',
        views.create_solution,
        name='create_solution'
    ),
    path(
    'evaluate/<int:solution_id>/',
    views.evaluate_solution,
    name='evaluate_solution'
        ),
    path(
    'community-evaluate/<int:solution_id>/',
    views.submit_community_evaluation,
    name='submit_community_evaluation'
    ),
]


