from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from problems.models import Problem
from .models import Solution
from .forms import SolutionForm, SolutionEvaluationForm,CommunityEvaluationForm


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



@login_required
def evaluate_solution(request, solution_id):

    solution = get_object_or_404(Solution, id=solution_id)

    if request.method == 'POST':
        form = SolutionEvaluationForm(request.POST, instance=solution)

        if form.is_valid():
            form.save()

            return redirect(
                'problem_detail',
                problem_id=solution.problem.id
            )

    else:
        form = SolutionEvaluationForm(instance=solution)

    return render(
        request,
        'solutions/evaluate_solution.html',
        {
            'form': form,
            'solution': solution,
        }
    )

@login_required
def submit_community_evaluation(request, solution_id):

    solution = get_object_or_404(Solution, id=solution_id)

    if request.method == 'POST':
        form = CommunityEvaluationForm(request.POST)

        if form.is_valid():
            evaluation = form.save(commit=False)

            evaluation.solution = solution
            evaluation.evaluated_by = request.user

            evaluation.save()

            return redirect(
                'problem_detail',
                problem_id=solution.problem.id
            )

    else:
        form = CommunityEvaluationForm()

    return render(
        request,
        'solutions/submit_community_evaluation.html',
        {
            'form': form,
            'solution': solution
        }
    )