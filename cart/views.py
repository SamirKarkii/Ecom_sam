from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product
# 1. ADD THIS IMPORT
from django.contrib.auth.decorators import login_required

# 2. ADD THIS DECORATOR to protect the 'Add' function
@login_required
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    cart[product_id_str] = cart.get(product_id_str, 0) + 1
    request.session['cart'] = cart
    return redirect('cart:view_cart')

# 3. ADD THIS DECORATOR to protect the 'View' function
@login_required
def view_cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=int(product_id))
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
        
    return render(request, 'cart/cart_detail.html', {'cart_items': cart_items, 'total': total})