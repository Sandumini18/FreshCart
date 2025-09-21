from django.urls import path
from . import views

app_name = 'item'

urlpatterns = [
    path('items/', views.items, name='items'),
    path('detail/<int:id>', views.detail, name='detail'),
    path('category/<int:id>', views.category, name='category'),
    path('search/', views.search, name='search'),
    path('new/item/', views.newItem, name='newItem'),
    path('new/category/', views.newCategory, name='newCategory'),
    path('new/measuringUnit/', views.newMeasuringUnit, name='newMeasuringUnit'),

]