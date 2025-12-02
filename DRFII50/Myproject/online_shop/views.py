from rest_framework import viewsets

from .models import Category, ProductCategory
from .serializer import CategorySerializer, ProductCategorySerializer
from rest_framework.response viewsets

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductCategoryViewSet(viewsets.ModelViewSet):
    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializer

