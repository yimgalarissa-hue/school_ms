from django.shortcuts import render

from .models import classe
from django.views.generic import ListView 

def classeList(request):
    all_classe = classe.objects.all()

    return render(request, 'classe/classe_list.html', {'classe':all_classe})

class classeListView(ListView):
    model = classe
