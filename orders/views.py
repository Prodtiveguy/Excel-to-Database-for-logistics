from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Order, OrderHistory
from django.views.decorators.http import require_POST

# Create your views here.

def order_list(request):
    allOrders = Order.objects.all()
    return render(request, "orders/order_list.html", {"orders": allOrders})
    
@require_POST
def mark_delivered(request, pk):
    order = get_object_or_404(Order, pk=pk)
    order.delivered = True
    order.save()
    OrderHistory.objects.create(order=order,event="done")
    return redirect("/orders/")


@require_POST
def mark_pending(request, pk):
    order = get_object_or_404(Order, pk=pk)
    order.delivered = False
    order.save()
    OrderHistory.objects.create(order=order,event="undone")
    return redirect("/orders/")