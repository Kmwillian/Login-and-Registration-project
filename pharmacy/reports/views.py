from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone
from inventory.models import Product
from sales.models import Sale, Payment


@login_required
def overview(request):
    today = timezone.localdate()
    sales_today = Sale.objects.filter(created_at__date=today)
    total_revenue_today = sum(p.amount for p in Payment.objects.filter(sale__in=sales_today))

    context = {
        'sales_today': sales_today,
        'total_revenue_today': total_revenue_today,
        'low_stock': Product.objects.filter(quantity__lte=5),
        'expired': Product.objects.filter(expiry_date__lt=today),
    }
    return render(request, 'reports/overview.html', context)
