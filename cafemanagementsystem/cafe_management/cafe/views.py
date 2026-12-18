from django.shortcuts import redirect, render
from rest_framework import viewsets
from .models import Customer, MenuItem, Order, OrderItem
from .serializers import CustomerSerializer, MenuItemSerializer, OrderItemSerializer, OrderSerializer
from decimal import Decimal
# --- HTML Template Views ---
def menu_list(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        price = request.POST.get('price', '').strip()
        if name and price:
            MenuItem.objects.create(name=name, price=Decimal(price))
        return redirect('menu_list')

    return render(request, 'cafe/menu_list.html', {'menu_items': MenuItem.objects.all()})


def order_list(request):
    return render(request, 'cafe/order_list.html', {'orders': Order.objects.all().order_by('-created_at')})
def create_order(request):
    if request.method == 'POST':
        phone = request.POST.get('customer_phone', '').strip()
        customer = Customer.objects.get_or_create(phone=phone, defaults={'name': request.POST.get('customer_name') or 'Guest'})[0] if phone else None
        order = Order.objects.create(customer=customer, total_amount=Decimal('0.00'))  # <-- 2. Set as Decimal('0.00')

        for item in MenuItem.objects.all():
            qty = int(request.POST.get(f'qty_{item.id}', 0) or 0)
            if qty > 0:
                OrderItem.objects.create(order=order, menu_item=item, quantity=qty, unit_price=item.price)
                order.total_amount += item.price * qty

        order.save()
        return redirect('order_list')

    return render(request, 'cafe/create_order.html', {'menu_items': MenuItem.objects.all()})

# --- DRF API ViewSets ---
class CustomerViewSet(viewsets.ModelViewSet):
    queryset, serializer_class = Customer.objects.all(), CustomerSerializer

class MenuItemViewSet(viewsets.ModelViewSet):
    queryset, serializer_class = MenuItem.objects.all(), MenuItemSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset, serializer_class = Order.objects.all(), OrderSerializer

class OrderItemViewSet(viewsets.ModelViewSet):
    queryset, serializer_class = OrderItem.objects.all(), OrderItemSerializer

