from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib.auth import authenticate, login
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import Group
from .forms import RegisterForm,ProfileForm
from .models import Profile
from problems.models import Problem



def home(request):
    problems = Problem.objects.all().order_by('-created_at')

    return render(
        request,
        'accounts/index.html',
        {'problems': problems}
    )

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            group = Group.objects.get(name='Community Members')
            user.groups.add(group)

            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        else:
            error = "Invalid username or password."
            return render(request, 'accounts/login.html', {'error': error})

    return render(request, 'accounts/login.html')

@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')

@login_required
@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def edit_profile(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        'accounts/edit_profile.html',
        {'form': form}
    )

@login_required
def my_profile(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    return render(
        request,
        'accounts/my_profile.html',
        {'profile': profile}
    )