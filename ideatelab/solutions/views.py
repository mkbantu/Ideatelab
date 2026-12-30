from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from problems.models import Problem
from .forms import SolutionForm


@login_required
def create_solution(request, problem_id):
    problem = get_object_or_404(Problem, id=problem_id)

    if request.method == 'POST':
        form = SolutionForm(request.POST)

        if form.is_valid():
            solution = form.save(commit=False)

            solution.problem = problem
            solution.proposed_by = request.user

            solution.save()

            return redirect('problem_detail', problem_id=problem.id)

    else:
        form = SolutionForm()

    return render(
        request,
        'solutions/create_solution.html',
        {
            'form': form,
            'problem': problem,
        }
    )