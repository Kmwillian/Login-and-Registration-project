from django.urls import path
from . import views

urlpatterns = [
    path('pos/', views.pos, name='pos'),
    path('pos/add/', views.pos_add_item, name='pos_add_item'),
    path('pos/summary/', views.pos_summary, name='pos_summary'),
    path('pos/pay/', views.pos_pay, name='pos_pay'),
    path('sale/<int:pk>/', views.sale_detail, name='sale_detail'),
]