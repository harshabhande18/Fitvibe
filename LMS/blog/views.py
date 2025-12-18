from django.shortcuts import render

# Create your views here.
def create(request):
    return render (request,'blog/create.html')

def delete(request):
    return render (request,'blog/delete.html')

def update(request):
    return render (request,'blog/update.html')


