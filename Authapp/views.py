from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

from Authapp.models import MembershipPlan
def  my_function():
    from Authapp.models import contact,Enrollment,Trainer,MembershipPlan

# Create your views here.


def Home(request):
    return render(request,"index.html")

def signup(request):
    return render(request,"signup.html")

def login(request):
    return render(request,"login.html")

def Enrollment(request):
    return render(request,"Enrollment.html")

def enroll(request):
    Membership=MembershipPlan.objects.all()
    context={'Membership':Membership}
    return render(request,"enroll.html",context)


def signup(request):
    if  request.method=="POST":
        fname=request.POST.get('fname')
        email=request.POST.get('email')
        pass1=request.POST.get('pass1')
        pass2=request.POST.get('pass2')
        
        if pass2<pass1:
            messages.info(request,"Password is not Matching")
            return redirect('/signup')
       

        try:
            if User.objects.get(email=email):
                messages.warning(request,"Email is Taken")
                return redirect('/signup')
            
        except Exception as identifier:
            pass
            myuser=User.objects.create_user(email,pass1,pass2)
        myuser.save()
        messages.success(request,"User is created Please Login")
        return redirect('/login')

    return render(request,"signup.html")

def login(request):
    if  request.method=="POST":
        fname=request.POST.get('fname')
        email=request.POST.get('email')
        pass1=request.POST.get('pass1')
        myuser=authenticate(email=email,password=pass1)
        if myuser is not None:
            login(request,myuser)
            messages.success(request,"Login Successful")
            return redirect('/')
        else:
            messages.error(request,"Invalid Credentials")
    
    return render(request,"login.html")

def Contact(request):
    pass
    return render(request,"contact.html")

def contact(request):
    if request.method=="POST":
        fname=request.POST.get('fname')
        email=request.POST.get('email')
        pass1=request.POST.get('pass1')
        desc=request.POST.get('desc')
        myquery=contact(name=fname,email=email,pass1=pass1,description=desc)
        myquery.save()

        messages.info(request,"Thanks for contacting us, we will get back to you soon")
        return redirect('/contact')
    return render(request,"contact.html")
