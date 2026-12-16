
from django.db import models
# Create your models here.
class Books(models.Model):
     
     book_name = models.CharField(max_length=120)    
     book_author = models.CharField(max_length=120)    
     Publishing_year = models.PositiveIntegerField()
     # Useful if existing rows don't need a value
     publisher = models.CharField(max_length=100, null=True, blank=True)


     def __str__(self):
          return self.book_name    

