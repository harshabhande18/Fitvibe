from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request,'homebride.html')

def delete(request):
    return render(request,'deletebride.html')

def create(request):
    return render(request,'createbride.html')
