from django.shortcuts import render

# Create your views here.
def create(request):
    return render(request,'author/create.html')

def delete(request):
    return render(request,'author/delete.html')

def update(request):
    return render(request,'author/update.html')