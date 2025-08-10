from django.db import models

# Create your models here.
class Student(models.Model):
    stid=models.IntegerField()
    rollno=models.TextField()
    name=models.CharField(max_length=8)
    dept=models.CharField(max_length=15)
    address=models.TextField()
    def _str_(self):
        return str(self.stid)
# create users 
class User(models.Model):
    name=models.CharField(max_length=8)
    address=models.TextField()
    phn=models.IntegerField()
    def _str_(self):
        return str(self.name)
#create product
class Product(models.Model):
    proid=models.IntegerField()
    proname=models.CharField(max_length=8)
    proprice=models.IntegerField()
    def __str__(self):
        return str(self.proid)