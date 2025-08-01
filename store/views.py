from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from .models import Category, Product, ProductInCart
from django.core.handlers.wsgi import WSGIRequest
from django.contrib.auth import login, logout, authenticate
from accounts.forms import RegisterForm
from accounts.models import Account
from django.db.models import QuerySet

# store views
def index_view(request: WSGIRequest) -> HttpResponse:
    ctgs = Category.objects.all()
    products = Product.objects.all()
    
    filtered_products = products
    filter_ctg = request.GET.get("filter_ctg")

    if filter_ctg:
        filtered_ctg = ctgs.filter(slug=filter_ctg).first()
        filtered_products = products.filter(product_ctg=filtered_ctg)

    data = {
        "ctgs": ctgs,
        "products": products,
        "filter_ctg": filter_ctg,
        "filtered_products": filtered_products
    }
    
    return render(request, "store/index.html", data)

def product_info_view(request: WSGIRequest, product_id) -> HttpResponse:
    product = get_object_or_404(Product, id=product_id)
    products_in_cart = ProductInCart.objects.filter(account=request.user)
    saving_product_in_cart = products_in_cart.filter(product_type=product).first()

    quantity = request.POST.get("quantity")
    if request.method == "POST" and quantity:
        print(quantity)
        if saving_product_in_cart:
            print("Include")
            saving_product_in_cart.quantity = quantity
            saving_product_in_cart.save()
        else:
            print("Not include")
            new_product_in_cart = ProductInCart()
            new_product_in_cart.quantity = quantity
            new_product_in_cart.account = request.user
            new_product_in_cart.product_type = product
            new_product_in_cart.save()

        return redirect("cart")

    data = {
        "product": product,
        "quantity": lambda: saving_product_in_cart.quantity if saving_product_in_cart is not None else 1,
    }

    return render(request, "store/product_info.html", data)

def cart_view(request: WSGIRequest):
    products = Product.objects.all()
    products_in_cart = ProductInCart.objects.filter(account=request.user)
    product_types_in_cart = [product.product_type for product in products_in_cart]

    class ProductsInCartGeneral:
        def __init__(self, id, title, description, ctg, price, image, quantity):
            self.id = id
            self.title = title
            self.description = description
            self.ctg = ctg
            self.price = price
            self.image = image
            self.quantity = quantity
            self.total_price = self.price * self.quantity

        def __str__(self):
            return f"{self.title}"

    products_in_cart_general = [ProductsInCartGeneral(product.id, product.title, product.description, product.product_ctg, product.price, product.image, products_in_cart.filter(product_type=product).first().quantity) for product in products if product in product_types_in_cart]
    total = 0

    for product in products_in_cart_general:
        total += product.total_price

    data = {
        "products": products,
        "products_in_cart_general": products_in_cart_general,
        "total": total,
    }
    
    return render(request, "store/cart.html", data)

def delete_product(request: WSGIRequest, product_id: int) -> HttpResponse:
    products_in_cart = ProductInCart.objects.filter(account=request.user)
    product_in_cart = products_in_cart.filter(product_type=product_id)

    product_in_cart.delete()
    return redirect("cart")