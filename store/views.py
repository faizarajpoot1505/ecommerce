from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category
from .forms import CheckoutForm
from .models import Order, OrderItem, Product

# Create your views here.
def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)
    return render(request, 'store/category.html', {'category': category, 'products': products})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'store/product_detail.html', {'product': product})

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart_view')


def decrease_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        if cart[str(product_id)] > 1:
            cart[str(product_id)] -= 1
        else:
            del cart[str(product_id)]
    request.session['cart'] = cart
    return redirect('cart_view')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
    request.session['cart'] = cart
    return redirect('cart_view')

def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            continue 

        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal })

    return render(request, 'store/cart.html', {'cart_items':cart_items, 'total': total})


def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('cart_view')
    
    if request.method == 'POST':
        name = request.POST['name']
        phone = request.POST['phone']
        address = request.POST['address']

        total = 0
        order_items = []

        for product_id, quantity in cart.items():
            product = Product.objects.get(id=product_id)
            subtotal = product.price * quantity
            total += subtotal

            order_items.append((product, quantity, subtotal))

        order = Order.objects.create(
            customer_name=name,
            phone=phone,
            address=address,
            total_price=total
        )

        for product, quantity, price in order_items:
            OrderItem.objects.create(
                order=order,
                product = product,
                quantity=quantity,
                price=price
            )

        del request.session['cart']

        return redirect('order_success', order_id=order.id)
    

    return render(request, 'store/checkout.html')
    

def order_success(request, order_id):
    order = Order.objects.get(id=order_id)
    return render(request, 'store/success.html', {'order': order})



