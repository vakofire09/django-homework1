from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def home(request):
    categories = Category.objects.all()
    return render(request, "store/home.html", {"categories": categories})

def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    products = category.products.all()
    return render(request, "store/category_detail.html", {"category": category, "products": products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "store/product_detail.html", {"product": product})

def discounted_products(request):
    products = Product.objects.filter(discount=True)
    return render(request, "store/discounted_products.html", {"products": products})
