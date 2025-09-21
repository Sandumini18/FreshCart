from django import forms
from .models import Item, Category, Unit

class NewItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = '__all__'

class NewCategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'

class NewMeasuringUnitForm(forms.ModelForm):
    class Meta:
        model = Unit
        fields = '__all__'
