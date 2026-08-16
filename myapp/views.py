from django.shortcuts import render

from django.http import HttpResponse

from myapp.models import contact_tbl, Signup


# Create your views here.
def index(request):
    return render(request,"index.html")

def contact(request):
    return render(request,"contact.html")

def contact_code(request):
    a=request.POST.get('name')
    b=request.POST.get('email')
    c=request.POST.get('subject')
    d=request.POST.get('message')
    contact_tbl.objects.create(name=a,email=b,subject=c,message=d)
    return HttpResponse("<script>alert('Data have been sent successfully'); window.location.href='../login'</script>")

def about(request):
    return render(request,"about.html")

def cart(request):
    return render(request,"cart.html")

def login(request):
    return render(request,"login.html")

def product(request):
    return render(request,"products.html")
def signup(request):
    return render(request,"signup.html")

def signupcode(request):
    email=request.POST.get('email')
    password=request.POST.get('password')
    Signup.objects.create(email=email,password=password)
    return HttpResponse("<script>alert('Sign Up Success'); window.location.href='../login'</script>")

def logincode(request):
    email=request.POST.get('email')
    password=request.POST.get('password')
    data=Signup.objects.get(email=email)
    if not data:
        return HttpResponse("<script>alert('Email Sahi dal bhai'); window.location.href='../login'</script>")
    if data.password != password:
        return HttpResponse("<script>alert('Password Sahi dal bhai'); window.location.href='../login'</script>")
    else:
        return HttpResponse("<script>alert('Login ho gya bhai'); window.location.href='../dashboard'</script>")

def dashboard(request):
    return render(request,"dashboard.html")

def contactdash(abhay):
    data = contact_tbl.objects.all()
    return render(abhay, 'contactdash.html',{"data":data})