"""
Views
=====
Each function below handles one page: it receives the request,
does some logic, and returns a rendered HTML template.
"""

from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm

from .models import Product, Category, Order, OrderItem, Profile
from .forms import RegisterForm, CheckoutForm


# ---------- Helper functions for the session-based cart ----------

def _get_cart(request):
    """Cart is stored in the session as {product_id_as_string: quantity}."""
    return request.session.get('cart', {})


def _save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True


def _cart_items_with_products(cart):
    """Turn {product_id: qty} into a list of dicts with product + subtotal, for display."""
    items = []
    total = Decimal('0.00')
    for product_id, qty in cart.items():
        product = Product.objects.filter(id=product_id).first()
        if not product:
            continue
        subtotal = product.price * qty
        total += subtotal
        items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})
    return items, total


# ---------- Public pages ----------

def home(request):
    featured_products = Product.objects.filter(is_featured=True)[:8]
    if not featured_products:
        featured_products = Product.objects.all()[:8]
    return render(request, 'store/home.html', {'featured_products': featured_products})


def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)

    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)

    return render(request, 'store/product_list.html', {
        'products': products,
        'categories': categories,
        'selected_category': category_id,
        'query': query or '',
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})


# ---------- Cart ----------

def cart_view(request):
    cart = _get_cart(request)
    items, total = _cart_items_with_products(cart)
    return render(request, 'store/cart.html', {'items': items, 'total': total})


def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = _get_cart(request)
    key = str(product.id)
    cart[key] = cart.get(key, 0) + 1
    _save_cart(request, cart)
    messages.success(request, f'"{product.name}" added to your cart.')
    next_url = request.POST.get('next') or request.GET.get('next') or 'product_list'
    return redirect(next_url)


def cart_update(request, pk):
    cart = _get_cart(request)
    key = str(pk)
    if key in cart:
        try:
            qty = int(request.POST.get('quantity', 1))
        except ValueError:
            qty = 1
        if qty <= 0:
            del cart[key]
        else:
            cart[key] = qty
        _save_cart(request, cart)
    return redirect('cart')


def cart_remove(request, pk):
    cart = _get_cart(request)
    key = str(pk)
    if key in cart:
        del cart[key]
        _save_cart(request, cart)
        messages.info(request, 'Item removed from cart.')
    return redirect('cart')


# ---------- Authentication ----------

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Welcome! Your account has been created.')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'store/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
            )
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('home')
        messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'store/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


# ---------- Checkout / Orders ----------

@login_required
def checkout_view(request):
    cart = _get_cart(request)
    items, total = _cart_items_with_products(cart)

    if not items:
        messages.warning(request, 'Your cart is empty.')
        return redirect('product_list')

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()

            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['product'].price,
                    quantity=item['quantity'],
                )

            _save_cart(request, {})  # empty the cart
            return redirect('order_confirmation', pk=order.pk)
    else:
        form = CheckoutForm()

    return render(request, 'store/checkout.html', {'form': form, 'items': items, 'total': total})


@login_required
def order_confirmation(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'store/order_confirmation.html', {'order': order})


# ---------- Dashboard ----------

@login_required
def dashboard_view(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/dashboard.html', {'orders': orders})
