from django.shortcuts import render
from .models import Product

def product_list(request):
    products = Product.objects.all()  # DB에 있는 모든 상품 가져오기
    return render(request, 'shop/product_list.html', {'products': products})