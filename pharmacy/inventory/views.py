from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from accounts.decorators import admin_required
from .models import Product, Category
from django.contrib import messages


@login_required
def products(request):
    items = Product.objects.select_related('category').all().order_by('name')
    categories = Category.objects.all()
    return render(request, 'inventory/products.html', {'items': items, 'categories': categories})


@admin_required
def product_create(request):
    if request.method == 'POST':
        sku = request.POST.get('sku')
        name = request.POST.get('name')
        category_id = request.POST.get('category')
        selling_price = request.POST.get('selling_price')
        reorder_level = request.POST.get('reorder_level') or 5
        if not (sku and name and selling_price):
            messages.error(request, 'SKU, Name and Price are required')
        else:
            category = Category.objects.filter(id=category_id).first()
            Product.objects.create(
                sku=sku,
                name=name,
                category=category,
                selling_price=selling_price,
                reorder_level=reorder_level,
            )
            messages.success(request, 'Product added')
            return redirect('inventory:products')
    return render(request, 'inventory/product_form.html')


@admin_required
def product_edit(request, pk: int):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.name = request.POST.get('name') or product.name
        product.selling_price = request.POST.get('selling_price') or product.selling_price
        product.reorder_level = request.POST.get('reorder_level') or product.reorder_level
        product.save()
        messages.success(request, 'Product updated')
        return redirect('inventory:products')
    return render(request, 'inventory/product_form.html', {'product': product})


@admin_required
def product_stock(request, pk: int):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        delta = int(request.POST.get('delta', '0'))
        product.quantity = max(0, product.quantity + delta)
        product.save()
        messages.success(request, 'Stock updated')
        return redirect('inventory:products')
    return render(request, 'inventory/product_stock.html', {'product': product})
