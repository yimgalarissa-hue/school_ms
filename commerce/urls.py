from os import name
from django.contrib import admin
from django.urls import path, include
from . import settings
from django.conf.urls.static import static
from.view import contactPage, homePage, proposPage, basePage

urlpatterns = [
    path('admin/', admin.site.urls),
    path('contact',contactPage, name='contact-url'),
    path('home',homePage, name='home-url'),
    path('propos',proposPage, name='propos-url'),
    path('base',basePage),
    path('students/', include('students.urls')),
    path('classe/', include('classe.urls')),
    path('accounts/', include('accounts.urls')),


]

if settings.DEBUG :
    urlpatterns += static( settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)