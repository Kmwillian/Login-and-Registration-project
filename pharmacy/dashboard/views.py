from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone
from inventory.models import Product
from sales.models import Sale


@login_required
def home(request):
    today = timezone.localdate()
    total_products = Product.objects.count()
    low_stock_count = Product.objects.filter(quantity__lte=models.F('reorder_level')).count() if total_products else 0
    expired_count = Product.objects.filter(expiry_date__lt=today).count()
    todays_sales_amount = sum(s.total_amount for s in Sale.objects.filter(created_at__date=today))

    context = {
        'total_products': total_products,
        'low_stock_count': low_stock_count,
        'expired_count': expired_count,
        'todays_sales_amount': todays_sales_amount,
    }
    return render(request, 'dashboard/home.html', context)
