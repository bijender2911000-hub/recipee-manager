from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    peoples=[
        {"Name":"Roshan","Age":21},
        {"Name":"ayur","Age":22},
        {"Name":"Nikita","Age":15},
        {"Name":"Mohan","Age":19},
        {"Name":"Pankaj","Age":12},
   ]
    # for i in peoples:
    #     print(i)
    return render(request,"index.html",context={"peoples":peoples})

def success(request):
    print("*"*10)
    return HttpResponse("<h1>This is my Success program</h1>")

def about(request):
    return render(request,"About.html")

def contact(request):
    return render(request,"Contact.html")