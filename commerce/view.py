from django.shortcuts import render

def contactPage(request):
    return render(request, 'contact.html')

def homePage(request):
    name=['larissa', 'paul', 'addrienne']
    age=18
    return render(request, 'home.html',{'myname':name, 'myage':age})

def proposPage(request):
    return render (request, 'propos.html')   

def basePage(request):
    return render (request, 'base.html') 