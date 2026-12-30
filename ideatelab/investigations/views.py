from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from problems.models import Problem
from .forms import InvestigationForm


@login_required
def create_investigation(request, problem_id):

    problem = get_object_or_404(Problem, id=problem_id)

    if request.method == 'POST':
        form = InvestigationForm(request.POST)

        if form.is_valid():
            investigation = form.save(commit=False)

            investigation.problem = problem
            investigation.investigated_by = request.user

            investigation.save()

            return redirect('problem_detail', problem_id=problem.id)

    else:
        form = InvestigationForm()

    return render(
        request,
        'investigations/create_investigation.html',
        {
            'form': form,
            'problem': problem,
        }
    )