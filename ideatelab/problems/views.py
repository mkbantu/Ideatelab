from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ProblemForm


@login_required
def report_problem(request):

    if request.method == 'POST':
        form = ProblemForm(request.POST)

        if form.is_valid():
            problem = form.save(commit=False)

            problem.reported_by = request.user

            problem.save()

            return redirect('dashboard')

    else:
        form = ProblemForm()

    return render(
        request,
        'problems/report_problem.html',
        {'form': form}
    )