from django.shortcuts import render

# Create your views here.
def home(request):
    return render (request,'home.html')

def add(request):
    if request.method=='POST':
        num1= int(request.POST['num1'])
        num2= int(request.POST['num2'])
        result=num1 + num2
        data={'result': result,'n1':num1, 'n2':num2}
        return render(request,'add.html',data)
    else:
        return render (request,'add.html')
    
def sub(request):
    if request.method=='POST':
        num1= int(request.POST['num1'])
        num2= int(request.POST['num2'])
        result=num1 - num2
        data={'result': result,'n1':num1, 'n2':num2}
        return render(request,'sub.html',data)
    else:
        return render (request,'sub.html')