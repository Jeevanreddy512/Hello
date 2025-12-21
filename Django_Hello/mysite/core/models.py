from django.db import models

# Create your models here.

class Employee(models.Model):
    name = models.CharField(max_length=100)
    technology = models.CharField(max_length=50)
    experience = models.IntegerField()

    def __str__(self):
        return self.name
