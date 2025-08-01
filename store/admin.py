from django.contrib import admin
from store.models import Category, Product, ProductInCart

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    list_display = ["id", "name"]
    search_fields = ["id", "slug"]
    ordering = ["id"]
    

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ["id", "title", "description", "product_ctg", "price", "image"]
    list_filter = ["product_ctg"]
    search_fields = ["id", "slug"]
    ordering = ["id"]

@admin.register(ProductInCart)
class ProductInCartAdmin(admin.ModelAdmin):
    list_display = ["id", "product_type", "account", "quantity"]
    search_fields = ["product_type", "account"]
    list_filter = ["account"]
    ordering = ["id"]