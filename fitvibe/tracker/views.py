from django.shortcuts import render, redirect
from .models import Profile, Workout

def signin(request):
  return render(request, 'signin.html')


def profile(request):
  if request.method == 'POST':
    Profile.objects.create(
    name=request.POST['name'],
    age=request.POST['age'],
    gender=request.POST['gender'],
    height=request.POST['height'],
    weight=request.POST['weight'],
    goal=request.POST['goal'], 
    )
    return redirect('dashboard')
  return render(request, 'profile.html')


def dashboard(request):
  user = Profile.objects.last()
  return render(request, 'dashboard.html', {'user': user})


def workout(request):
  if request.method == 'POST':
    Workout.objects.create(
    name=request.POST['name'],
    type=request.POST['type'],
    duration=request.POST['duration'],
    calories=request.POST['calories'],
    )
    workouts = Workout.objects.all()
    return render(request, 'workout.html', {'workouts': workouts})


def exercise(request):
  return render(request, 'exercise.html')


def water(request):
  return render(request, 'water.html')


def progress(request):
  return render(request, 'progress.html')


def blog(request):
  return render(request, 'blog.html')