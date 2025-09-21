from django.shortcuts import render, get_object_or_404, redirect
from .models import Cart, CartItem
from item.models import Item

def cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart)
    return render(request, 'cart.html',{
        'items' : items,
        'cart' : cart,
    })

def add_to_cart(request, id):
    item = get_object_or_404(Item, id=id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    CartItem.objects.get_or_create(cart=cart, item=item)
    return redirect('cart:cart')

def delete_from_cart(request, id):
    cart = Cart.objects.get(user=request.user)
    cartItem = CartItem.objects.get(id=id)
    cartItem.delete()
    return redirect('cart:cart')

