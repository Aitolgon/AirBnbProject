from django.urls import path, include
from .views import CategoryViewSet, ProductCategoryViewSet
from rest_framework import routers

routers = routers.DefaultRouter()
routers.register(r'categories', CategoryViewSet)
routers.register(r'products', ProductCategoryViewSet)

urlpatterns = [
    path('', include(routers.urls)),

]
