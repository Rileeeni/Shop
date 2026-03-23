from django.shortcuts import render
from rest_framework import generics
from rest_framework.generics import CreateAPIView
from django.contrib.auth.models import User

from .models import Product
from .serializers import ProductSerializer


# Create your views here.

from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer

class ProductModelViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
class UserView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = ProductSerializer
