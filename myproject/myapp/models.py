from django.db import models
# Create your models here.

class Contact(models.Model):
    name = models.CharField(max_length=100)
    #class_field=models.CharField(max_length=20, null=True, blank=True)
    course = models.CharField(max_length=100)
    contactno = models.CharField( max_length=10)
    email = models.EmailField()
    address = models.CharField(max_length=100)
    pwd = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.email})"