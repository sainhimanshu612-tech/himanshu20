from django.db import models

# Create your models here.

class user_data(models.Model):
  name=models.CharField(max_length=50)
  email=models.EmailField()  
  date=models.DateField()
  create_at=models.DateTimeField(auto_now_add=True)
 
 
  
class data(models.Model):
  name=models.CharField(max_length=50)
  email=models.EmailField()
  password=models.CharField(max_length=60)
  photo=models.ImageField(upload_to="images/")
  
  
class admin_data(models.Model):
  username=models.CharField(max_length=50)
  email=models.EmailField()
  password=models.CharField(max_length=100)
  photo=models.ImageField(upload_to="images/")