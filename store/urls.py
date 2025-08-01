from django.urls import path
from .views import index_view, product_info_view, cart_view, delete_product


urlpatterns = [
    path('', index_view, name="index"),
    path('cart/', cart_view, name="cart"),
    path("info/<int:product_id>", product_info_view, name="product_info"),
    path("delete_product/<int:product_id>", delete_product, name="delete_product"),
]