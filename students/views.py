from django.shortcuts import render
from .models import Students
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from rest_framework import viewsets
from .serializers import StudentsSerializer

def studentList(request):
    all_students = Students.objects.all()

    return render(request, 'students/students_list.html', {'students':all_students})

class StudentsListView(ListView):
    model = Students

    def get_queryset(self):
       queryset = super().get_queryset()
       query = self.request.GET.get('q')
       if query:
            queryset = Students.objects.filter(name__icontains = query)
       return queryset
    

class StudentsDetailView(DetailView):
    model = Students

class StudentsCreateView(CreateView):
    model = Students
    fields = ('__all__')
    success_url='list'

class StudentsUpdateView(UpdateView):
    model = Students
    fields = ('__all__')

class StudentsDeleteView(DeleteView):
    model = Students
    success_url= reverse_lazy('list')

class StudentsViewsets(viewsets.ModelViewSet):  
    queryset = Students.objects.all()
    serializer_class = StudentsSerializer



    

