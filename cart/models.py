from django.db import models
from django.contrib.auth.models import User
from item.models import Item

class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    total_price = models.FloatField(default=0.0)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='cartItem', on_delete=models.CASCADE)
    item = models.ForeignKey(Item, related_name='cartItem', on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    price = models.FloatField(default=0.0)
