from django.contrib import admin
from django.urls import path
from products.views import product_api  # ده الربط مع الـ Logic بتاعك

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/products/', product_api), # ده اللينك اللي الفرونت هينادي عليه
]