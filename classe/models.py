from django.db import models

class classe (models.Model):
    name = models.CharField( max_length=100)
    niveau = models.CharField(max_length=6, choices=(('l1','L1'), ('l2','L2'), ('l3','L3'), ('m1','M1'),('m2','M2')))
    
    def __str__(self):
         return self.name
               
