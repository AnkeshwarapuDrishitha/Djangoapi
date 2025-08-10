from rest_framework import serializers
from .models import Student,User,Product
class StudentSerializer(serializers.ModelSerializer):
  class Meta:
   model=Student
   fields='__all__'
class UserSerializer(serializers.ModelSerializer):
  class Meta:
    model=User
    fields='__all__'
class ProductSerializer(serializers.ModelSerializer):
  class Meta:
    model=Product
    fields='__all__'

