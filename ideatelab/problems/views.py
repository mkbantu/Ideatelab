from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required,permission_required
from .forms import ProblemForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Problem,ProblemImage





@login_required
@permission_required('problems.add_problem')
def report_problem(request):

    if request.method == 'POST':
        form = ProblemForm(request.POST)

        if form.is_valid():
            problem = form.save(commit=False)
            problem.reported_by = request.user
            problem.save()

            # Retrieve all uploaded photographs
            images = request.FILES.getlist('images')

            # Save each photograph
            for image in images:
                ProblemImage.objects.create(
                    problem=problem,
                    image=image
                )

            return redirect('dashboard')

    else:
        form = ProblemForm()

    return render(
        request,
        'problems/report_problem.html',
        {'form': form}
    )


@login_required
def explore_problems(request):

    problems = Problem.objects.all().order_by('-created_at')

    return render(
        request,
        'problems/explore_problems.html',
        {'problems': problems}
    )

@login_required
def problem_detail(request, problem_id):

    problem = get_object_or_404(
        Problem,
        id=problem_id
    )

    return render(
        request,
        'problems/problem_detail.html',
        {'problem': problem}
    )

@login_required
def problem_detail(request, problem_id):

    problem = get_object_or_404(Problem, id=problem_id)
    solutions = problem.solutions.all().order_by('-created_at')

    investigations = problem.investigations.all().order_by('-created_at')

    return render(
        request,
        'problems/problem_detail.html',
        {
            'problem': problem,
            'investigations': investigations,
            'solutions': solutions,
        }
    )