from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate

from django.contrib.auth.forms import UserCreationForm

def login_user(request):
    if request.method == 'POST':

         usern = request.POST.get('username')
         pwd = request.POST.get('password') 
         user= authenticate(request, username= usern, password= pwd) 

         if user is not None:
             login(request, user)
             return redirect('list')
         else:
             return render (request, 'accounts/login.html')
            


    return render (request, 'accounts/login.html')


def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm (request.POST)

        if form.is_valid():
            form.save()
            return redirect ('login')
    form = UserCreationForm ()
    return render ( request, 'accounts/register.html', {'myform':form} )
 