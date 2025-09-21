from django.shortcuts import render
from item.models import Category, Item

def home(request):
    categories = Category.objects.all()[0:5]
    items = Item.objects.all()
    return render(request, 'home.html',{
        'categories': categories,
        'items': items,
    })
