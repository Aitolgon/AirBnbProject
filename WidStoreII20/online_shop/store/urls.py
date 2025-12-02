from django.urls import path, include
from .views import (UserProfileViewSet, CategoryListAPIView, SubCategoryListSerializer, CategoryDetailSerializer,
                    SubCategoryDetailAPIView,
                    ProductListSerializer, ProductDetailSerializer, ProductImageViewSet, ReviewViewSet,
                    CategoryListAPIView, CategoryDetailAPIView,
                    SubCategoryListAPIView, ProductListAPIView, ProductDetailAPIView)
from rest_framework import routers
router = routers.DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'images', ProductImageViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('categories/', CategoryListAPIView.as_view() , name='category-list'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view() , name='category-detail'),
    path('subcategories/', SubCategoryListAPIView.as_view() , name='subcategory-list'),
    path('subcategories/<int:pk>/', SubCategoryDetailAPIView.as_view() , name='subcategory-detail'),
    path('products/', ProductListAPIView.as_view() , name='product-list'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view() , name='product-detail'),


]