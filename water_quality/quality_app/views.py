from django.shortcuts import render 
from .models import User
from django.contrib.auth.hashers import make_password

# Create your views here.
def home(request):
    return render(request,"index.html")

def index(request):
    return render(request,"index.html")

def service(request):
    return render(request,"service.html")

def login(request):
    return render(request,"login.html")

def feature(request):
    return render(request,"feature.html")

def product(request):
    return render(request,"product.html")

def about(request):
    return render(request,"about.html")

def blog(request):
    return render(request,"blog.html")


def register(request):
    if request.method == "POST":
        phone = request.POST.get('phone')
        username = request.POST.get('name')
        address = request.POST.get('address')
        email = request.POST.get('email')
        password = request.POST.get('password')

        print("gfncnbvcnbvnb",phone,username,address,email,password)

        result = User.objects.create(email=email,phone=phone,fullname=username,address=address, password=make_password(password))
        result.save()
    return render(request, 'register.html')

