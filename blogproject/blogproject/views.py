from django.shortcuts import render

def home(request):
    return render (request,'home.html')

def contact(request):
    return render (request,'contact.html')

def career(request):
    return render (request,'career.html')

def gallery(request):
    return render (request,'gallery.html')

def register(request):
    return render (request,'register.html')

def signin(request):
    return render (request,'signin.html')
