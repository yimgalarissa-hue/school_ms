from django.db import models
from classe.models import classe
from django.urls import reverse

class Students (models.Model):
    name = models.CharField( max_length=100, blank=False)
    age= models.IntegerField()
    gender=models.CharField(max_length=6, choices=(('male','Male'), ('female','Female')))
    phone_number= models.IntegerField()
    bio=models.TextField()
    image = models.ImageField(upload_to='media/students_images/', default='', blank=True , null=True)
    created_date=models.DateTimeField(auto_now_add=True)
    classe = models.ForeignKey(classe, on_delete=models.CASCADE, default='')

    def __str__(self):
         return self.name

    
    def get_absolute_url(self):
        return reverse("details", kwargs={"pk": self.pk})
    
       


