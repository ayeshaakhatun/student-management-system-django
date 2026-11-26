from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    department = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.department})"
