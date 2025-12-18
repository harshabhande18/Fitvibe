from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'studentapp/home.html')

def contact(request):
    return render(request, 'studentapp/contact.html')