from django.shortcuts import render, redirect
from .models import Product, Category


def home(request):
    products = Product.objects.select_related("category").all()
    search_query = request.GET.get("q", "").strip()

    if search_query:
        products = products.filter(name__icontains=search_query)

    context = {
        "products": products, 
        "search_query": search_query
        
        }
    return render(request, "home.html", context)


def add_product(request):
    categories = Category.objects.all()

    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        quantity = request.POST.get("quantity")
        category_id = request.POST.get("category")

        category = Category.objects.get(id=category_id)

        Product.objects.create(
            name=name, price=price, 
            quantity=quantity, category=category
        )

        return redirect("home")

    context = {"categories": categories}
    return render(request, "add.html", context)


def edit_product(request, id):
    product = Product.objects.get(id=id)
    categories = Category.objects.all()

    if request.method == "POST":
        product.name = request.POST.get("name")
        product.price = request.POST.get("price")
        product.quantity = request.POST.get("quantity")

        category_id = request.POST.get("category")
        product.category = Category.objects.get(id=category_id)

        product.save()
        return redirect("home")

    context = {"product": product, "categories": categories}
    return render(request, "edit.html", context)


def delete_product(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect("home")
