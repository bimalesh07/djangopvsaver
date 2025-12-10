from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from todo import models
from todo.models import TODO
from django.contrib.auth import authenticate,login,logout
import logging
import sys
logger = logging.getLogger(__name__)

def signup(request):
    logger.warning("Signup view called")
    sys.stdout.flush()  # immediately output terminal me dikhega
    if request.method =='POST':
        fnm = request.POST.get('fnm')
        email = request.POST.get('email')
        pwd = request.POST.get('pwd')
        print(f"Form submitted: {fnm}, {email}, {pwd}")
        My_user = User.objects.create_user(fnm,email,pwd)
        My_user.save()
        return redirect('/login')

    sys.stdout.flush()
    
    return render(request,'sign.html')


def user_login(request):

    if request.method =='POST':
        fnm=request.POST.get('fnm')
        pwd=request.POST.get('pwd')
        user=authenticate(request,username=fnm, password=pwd)
        if user is not None:
            login(request, user)
            return redirect('/todopage')
        else:
            return redirect('/login')
        
    return render(request, 'login.html')

def todo_page(request):
    if request.method =='POST':
        title = request.POST.get('title')
        print(title)
        obj=models.TODO.objects.create(title=title, user=request.user)
        # obj.save()
        return redirect('/todopage')
    # ----------GET request ------------
    res=models.TODO.objects.filter(user=request.user).order_by('-date')
    return render(request,'todo.html',{'res':res})


def edit_todo(request, srno):
    obj = models.TODO.objects.get(srno=srno)   # get the todo item
    if request.method == 'POST':
        title = request.POST.get('title')
        obj.title = title
        obj.save()
        return redirect('/todopage')


    # ---------- GET request (show edit page) ------------
    return render(request, 'edit_todo.html', {'todo': obj})

def delete_todo(request, srno):
    obj= models.TODO.objects.get(srno=srno)
    obj.delete()
    return redirect('/todopage')

def signout(request):
    logout(request)
    return redirect('/login')

