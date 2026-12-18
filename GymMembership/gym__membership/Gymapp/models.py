

# Create your models here.
from django.db import models 
class Membership(models.Model):
    Membership_name = models.CharField(max_length=100, unique=True)
    def __str__(self):        
        return self.Membership_name 
    class Members(models.Model):    
        name = models.CharField(max_length=120)
        city = models.CharField(max_digits=12)   
        age = models.PositiveIntegerField()    
        Membership = models.ForeignKey(        
            Membership,       
            on_delete=models.CASCADE,        
            related_name='Members',    
            )    
        def __str__(self):        
            return self.name
