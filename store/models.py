from django.db import models
from accounts.models import Account

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.name
    
class Product(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField()
    description = models.TextField(null=True, blank=True)
    product_ctg = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    image = models.ImageField(upload_to="products/")
    
    def __str__(self):
        return self.title    
    

class ProductInCart(models.Model):
    product_type = models.ForeignKey(Product, on_delete=models.CASCADE)
    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)