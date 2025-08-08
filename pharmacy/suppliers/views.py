from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.decorators import admin_required
from django.contrib import messages
from .models import Supplier, Purchase
from inventory.models import Product


@login_required
def suppliers(request):
    return render(request, 'suppliers/list.html', {'suppliers': Supplier.objects.all()})


@admin_required
def supplier_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if not name:
            messages.error(request, 'Name required')
        else:
            Supplier.objects.create(name=name, email=request.POST.get('email', ''), phone=request.POST.get('phone', ''))
            return redirect('suppliers:suppliers')
    return render(request, 'suppliers/form.html')


@admin_required
def purchase_create(request):
    products = Product.objects.all()
    suppliers_qs = Supplier.objects.all()
    if request.method == 'POST':
        supplier_id = request.POST.get('supplier')
        product_id = request.POST.get('product')
        quantity = int(request.POST.get('quantity', '0'))
        unit_cost = request.POST.get('unit_cost', '0')
        supplier = Supplier.objects.get(id=supplier_id)
        product = Product.objects.get(id=product_id)
        Purchase.objects.create(supplier=supplier, product=product, quantity=quantity, unit_cost=unit_cost)
        product.quantity += quantity
        product.save()
        messages.success(request, 'Purchase recorded and stock updated')
        return redirect('inventory:products')
    return render(request, 'suppliers/purchase_form.html', {'products': products, 'suppliers': suppliers_qs})
