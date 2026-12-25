from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Product, Order, OrderItem

def items_in(request):
    cart = request.session.get('cart', {})
    items = [(p, cart[str(p.pk)]) for p in Product.objects.filter(pk__in=cart)]
    rows = [{'product': p, 'qty': q, 'sum': p.price * q} for p, q in items]
    return rows, sum(r['sum'] for r in rows)

def home(request):
    q = request.GET.get('q', '')
    return render(request, 'home.html', {'products': Product.objects.filter(name__icontains=q), 'q': q})

def cart(request):
    rows, total = items_in(request)
    return render(request, 'cart.html', {'rows': rows, 'total': total})

@require_POST
def add(request, pk):
    p = get_object_or_404(Product, pk=pk)
    c = request.session.get('cart', {})
    c[str(pk)] = c.get(str(pk), 0) + 1
    request.session['cart'] = c
    messages.success(request, f'{p.name} added to cart')
    return redirect('home')

@require_POST
def remove(request, pk):
    c = request.session.get('cart', {})
    c.pop(str(pk), None)
    request.session['cart'] = c
    return redirect('cart')

@login_required
def checkout(request):
    rows, total = items_in(request)
    if not rows:
        return redirect('cart')
    address = request.POST.get('address', '').strip()
    phone = request.POST.get('phone', '').strip()[:20]
    if request.method == 'POST' and address and phone:
        with transaction.atomic():
            order = Order.objects.create(user=request.user, address=address, phone=phone, total=total)
            for r in rows:
                OrderItem.objects.create(order=order, product=r['product'], quantity=r['qty'], price=r['product'].price)
        request.session['cart'] = {}
        messages.success(request, f'Order #{order.pk} placed. Pay cash on delivery.')
        return redirect('home')
    return render(request, 'checkout.html', {'total': total})

def signup(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect('home')
    return render(request, 'registration/signup.html', {'form': form})
