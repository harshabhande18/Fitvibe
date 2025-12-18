from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'homegroom.html')

def delete(request):
    return render(request,'deletegroom.html')

def create(request):
    return render(request,'creategroom.html')