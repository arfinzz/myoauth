from django.db import models

# Create your models here.
class LoginData(models.Model):
    code=models.CharField(max_length=100,primary_key=True)
    token=models.CharField(max_length=200)