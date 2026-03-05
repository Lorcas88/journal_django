from django.db import models
from django.utils import timezone

# Create your models here.
class Article(models.Model) :
    title = models.CharField(max_length=100) # Un campo de texto con límite [23]
    body = models.TextField() # Un campo de texto sin límite [23]
    # Usamos una función callback (timezone.now) sin ejecutarla para asignar la fecha automáticamente [22, 24]
    created_at = models.DateTimeField(default=timezone.now) 
    updated_at = models.DateTimeField(auto_now=True)

# def __str__(self):
#         return self.title # Define cómo se representa el objeto en texto [24]