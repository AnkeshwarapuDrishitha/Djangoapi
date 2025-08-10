from django.shortcuts import render
from django.http import HttpResponse
from .models import Student,User,Product

from .serializer import StudentSerializer,UserSerializer,ProductSerializer

from rest_framework import viewsets
# Create your views here.
#localhost:8000/myapp/students=>All CRUD operations
class StudentViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.all()
    serializer_class=StudentSerializer
class UserViewSet(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer
class ProductViewSet(viewsets.ModelViewSet):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer 