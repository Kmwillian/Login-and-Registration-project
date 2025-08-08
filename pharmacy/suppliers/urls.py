from django.urls import path
from . import views

urlpatterns = [
    path('', views.suppliers, name='suppliers'),
    path('add/', views.supplier_create, name='supplier_add'),
    path('purchase/', views.purchase_create, name='purchase_create'),
]