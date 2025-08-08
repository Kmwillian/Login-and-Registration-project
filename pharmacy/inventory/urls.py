from django.urls import path
from . import views

urlpatterns = [
    path('', views.products, name='products'),
    path('add/', views.product_create, name='product_add'),
    path('<int:pk>/edit/', views.product_edit, name='product_edit'),
    path('<int:pk>/stock/', views.product_stock, name='product_stock'),
]