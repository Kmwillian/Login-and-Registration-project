from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_POST
from django.utils import timezone
from inventory.models import Product
from .models import Sale, SaleItem, Payment


@login_required
def pos(request):
    if 'sale_id' not in request.session:
        sale = Sale.objects.create(served_by=request.user)
        request.session['sale_id'] = sale.id
    else:
        sale = Sale.objects.get(id=request.session['sale_id'])
    return render(request, 'sales/pos.html', {'sale': sale})


@login_required
@require_POST
def pos_add_item(request):
    sale = Sale.objects.get(id=request.session.get('sale_id'))
    sku = request.POST.get('sku')
    qty = int(request.POST.get('qty', '1'))
    product = get_object_or_404(Product, sku=sku)
    if product.quantity < qty:
        return HttpResponseBadRequest('Insufficient stock')
    item = SaleItem.objects.create(
        sale=sale,
        product=product,
        quantity=qty,
        unit_price=product.selling_price,
    )
    # reduce stock
    product.quantity -= qty
    product.save()
    return render(request, 'sales/partials/pos_items.html', {'sale': sale})


@login_required
def pos_summary(request):
    sale = Sale.objects.get(id=request.session.get('sale_id'))
    return render(request, 'sales/partials/pos_summary.html', {'sale': sale})


@login_required
@require_POST
def pos_pay(request):
    sale = Sale.objects.get(id=request.session.get('sale_id'))
    method = request.POST.get('method')
    amount = Decimal(request.POST.get('amount', '0'))
    reference = request.POST.get('reference', '')
    total = Decimal(sale.total_amount)
    if amount < total:
        return HttpResponseBadRequest('Amount is less than total')

    Payment.objects.create(sale=sale, method=method, amount=amount, reference=reference)

    sale_id = sale.id
    # clear session
    request.session.pop('sale_id', None)
    return redirect('sales:sale_detail', pk=sale_id)


@login_required
def sale_detail(request, pk: int):
    sale = get_object_or_404(Sale, pk=pk)
    return render(request, 'sales/sale_detail.html', {'sale': sale})
