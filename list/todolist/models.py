from django.db import models
class task(models.Model):
    a=models.CharField(max_length=30)
    b=models.CharField(max_length=20)
    c=models.DateTimeField()
