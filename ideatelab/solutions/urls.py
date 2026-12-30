from django.urls import path
from . import views

urlpatterns = [
    path(
        'create/<int:problem_id>/',
        views.create_solution,
        name='create_solution'
    ),
]