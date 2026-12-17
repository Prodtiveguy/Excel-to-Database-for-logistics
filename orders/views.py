from django.shortcuts import render
from django.http import HttpResponse
from .models import Order

# Create your views here.

def order_list(request):
    allOrders = Order.objects.all()
    return render(request, "orders/order_list.html", {"orders": allOrders})
    
