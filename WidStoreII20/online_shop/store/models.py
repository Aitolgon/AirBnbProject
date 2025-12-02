from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveIntegerField(validators=[MinValueValidator(15),
                                                  MaxValueValidator(70)],
                                      null=True, blank=True)
    phone = PhoneNumberField()
    STATUS_CHOICES = (
        ('gold', 'gold'),#75%
        ('silver', 'silver'),#50%
        ('bronze', 'bronze'),#25%
        ('simple', 'simple'),#0
    )
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='simple')
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
class Category(models.Model):
    category_image = models.ImageField(upload_to='category_images')
    category_name = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.category_name

class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='sub_categories')
    sub_category_name = models.CharField(max_length=50)

    def __str__(self):
        return self.sub_category_name

class Product(models.Model):
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='products')
    product_name = models.CharField(max_length=50, verbose_name='Название')
    price = models.PositiveIntegerField()
    article_number = models.PositiveIntegerField(unique=True)
    description = models.TextField()
    video = models. FileField(upload_to='product_videos', null=True, blank=True)
    created_data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_images')
    product_image = models.ImageField(upload_to='product_images')
    image = models.ImageField(upload_to='product_images', null=True, blank=True)

    def __str__(self):
        return f'{self.product_image}, {self.image}'


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    text = models.TextField()
    stars = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    created_data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.product}'

class Cart(models.Model):
    user = models.OneToOneField(UserProfile,on_delete=models.CASCADE)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)





