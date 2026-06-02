from django.shortcuts import render,redirect
from app1.models import user_data,data,admin_data
from django.contrib.sessions.models import Session
from django.contrib.auth.forms import AuthenticationForm
# Create your views here.

def home(request):
    if request.session.get("user_id"):
        user=data.objects.get(id=request.session.get("user_id"))
        if request.method == "POST":
            name = request.POST.get('name')
            email=request.POST.get('email')
            date = request.POST.get('date')
            print(name,email,date)
            user1=user_data.objects.create(name=name,email=email,date=date)
            user1.save()
        return render(request,"home.html",{'user':user})
    return render(request,"home.html")

def login(request):
    if request.session.get("user_id"):
        return redirect('home')
    if request.method == "POST":
        name = request.POST.get('name')
        password = request.POST.get('password')
    
        user = data.objects.filter(name=name, password=password).first()
    
        if user:
            request.session["user_id"] = user.id
            request.session["password"] = user.password
            return redirect('home')
        
    return render(request, "login.html")

def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email=request.POST.get('email')
        password1=request.POST.get('password1')
        password2=request.POST.get('password2')
        photo=request.FILES['photo']
        print(name,email,password1,password2,photo)
        if password1 != password2:
            print("hello wrong password")
            error="password  is not mache"
            return render(request,"register.html",{'error':error})
        user=data.objects.create(name=name,email=email,password=password1,photo=photo)
        user.save()  
        return redirect(login)
    return render(request,"register.html")

def logout(request):
    request.session.flush()
    return redirect('login')

def profile(request):
    if request.session.get("user_id"):
        user=data.objects.get(id=request.session.get("user_id"))
        return render(request,"profile.html",{'user':user})
    return render(request,"profile.html")

def edit(request):
    if request.session.get("user_id"):
        user=data.objects.get(id=request.session.get("user_id"))
        if request.method == "POST":
            user.name = request.POST.get("name")
            user.email = request.POST.get("email")
            if request.FILES.get('photo'):
                user.photo.delete()
                user.photo = request.FILES['photo']
            user.save()
            return redirect('profile')
    return render(request, "edit.html",{"user":user})

def button(request):
    return render(request,"admindata/button.html")

def chart(request):
    if request.session.get("admin_id"):
        admindata=admin_data.objects.get(id=request.session.get("admin_id"))
    return render(request,"admindata/chart.html",{"admindata":admindata})

def element(request):
    return render(request,"admindata/element.html")

def form(request):
    if request.session.get("admin_id"):
        admindata=admin_data.objects.get(id=request.session.get("admin_id"))
    return render(request,"admindata/form.html",{"admindata":admindata})

def index(request):
    if request.session.get("admin_id"):
        admindata=admin_data.objects.get(id=request.session.get("admin_id"))
        return render(request,"admindata/index.html",{'admindata':admindata})
    return redirect('logindata')

def signin(request):
    return render(request,"admindata/signin.html")

def signup(request):
    return render(request,"admindata/signup.html")

def table(request):
    if request.session.get("admin_id"):
        admindata=admin_data.objects.get(id=request.session.get("admin_id"))
        user=user_data.objects.all()
    return render(request,"admindata/table.html",{'user':user,"admindata":admindata})

def deep(request,id):
    print(id)
    user=user_data.objects.get(id=id)
    user.delete()
    return redirect(table)

def typography(request):
    return render(request,"admindata/typography.html")

def widget (request):
    if request.session.get("admin_id"):
        admindata=admin_data.objects.get(id=request.session.get("admin_id"))
    return render(request,"admindata/widget.html",{"admindata":admindata})

def blank(request):
    return render(request,"admindata/blank.html")

def logindata(request):
     if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username,password)

        user = admin_data.objects.filter(username=username, password=password).first()

        if user:
            request.session["admin_id"] = user.id
            request.session["password"] = user.password
            return redirect('index')
     return render(request,"admindata/logindata.html")
    
def registerdata(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email=request.POST.get('email')
        password1=request.POST.get('password1')
        password2=request.POST.get('password2')
        photo=request.FILES['photo']
        print(username,email,password1,password2,photo)
        user=admin_data.objects.create(username=username,email=email,password=password1,photo=photo)
        user.save()
        return redirect('logindata')
    return render(request,"admindata/registerdata.html")
       
def profiledata(request):
    if request.session.get("admin_id"):
        deep = admin_data.objects.get(id=request.session.get("admin_id"))
        return render(request,"admindata/profiledata.html",{'deep':deep})
    return render(request,"admindata/profiledata.html")

def logoutdata(request):
    request.session.flush()
    return redirect('logindata')