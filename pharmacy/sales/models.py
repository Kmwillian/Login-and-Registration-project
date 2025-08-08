from django.db import models
from django.utils import timezone
from inventory.models import Product


class Customer(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30, blank=True)

    def __str__(self) -> str:
        return self.name


class Sale(models.Model):
    created_at = models.DateTimeField(default=timezone.now)
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    served_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True)

    @property
    def total_amount(self):
        return sum(item.total_price for item in self.items.all())

    def __str__(self) -> str:
        return f"Sale #{self.id}"


class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)

    @property
    def total_price(self):
        return self.quantity * self.unit_price

    def __str__(self) -> str:
        return f"{self.product.name} x{self.quantity}"


class Payment(models.Model):
    CASH = 'cash'
    MPESA = 'mpesa'
    METHOD_CHOICES = [
        (CASH, 'Cash'),
        (MPESA, 'M-Pesa'),
    ]

    sale = models.ForeignKey(Sale, related_name='payments', on_delete=models.CASCADE)
    method = models.CharField(max_length=10, choices=METHOD_CHOICES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    reference = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self) -> str:
        return f"{self.method} {self.amount}"
