from django.shortcuts import render, get_object_or_404, redirect
from .models import Item, Category
from .forms import NewItemForm, NewCategoryForm, NewMeasuringUnitForm

def items(request):
    items = Item.objects.all()
    title = 'items'
    return render(request, 'items.html', {
        'items': items,
        'title': title,
    })

def detail(request, id):
    item = get_object_or_404(Item, id=id)
    return render(request, 'detail.html', {
        'item': item,
    })

def category(request, id):
    category = get_object_or_404(Category, id=id)
    items = Item.objects.filter(category=category)
    title = category.name
    return render(request, 'items.html',{
        'category': category,
        'items': items,
        'title': title,
    })

def search(request):
    query = request.GET.get('query', '')
    if query:
        items = Item.objects.filter(name__icontains=query)
    else:
        return redirect('home:home')
    title = query
    return render(request, 'items.html',{
        'items': items,
        'query': query,
        'title': title,
    })

def newItem(request):
    if request.method == 'POST':
        form = NewItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('item:items')
    else:
        form = NewItemForm()
    return render(request, 'forms.html',{
        'form': form,
    })

def newCategory(request):
    if request.method == 'POST':
        form = NewCategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home:home')
    else:
        form = NewCategoryForm()
    return render(request, 'forms.html',{
        'form': form,
    })

def newMeasuringUnit(request):
    if request.method == 'POST':
        form = NewMeasuringUnitForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home:home')
    else:
        form = NewMeasuringUnitForm()
    return render(request, 'forms.html',{
        'form': form,
    })