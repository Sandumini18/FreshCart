from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='category_images', null=True, blank=True)
    parent = models.ForeignKey('self', related_name='subcategory', null=True, blank=True, on_delete=models.CASCADE )

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name
    
class Unit(models.Model):
    name = models.CharField(max_length=50)
    symbol = models.CharField(max_length=10)

    def __str__(self):
        return self.name
    
class Item(models.Model):
    name = models.CharField(max_length=255)
    price = models.FloatField()
    image = models.ImageField(upload_to='item_images')
    quantity = models.IntegerField()
    unit = models.ForeignKey(Unit, related_name='item', on_delete=models.CASCADE)
    category = models.ForeignKey(Category, related_name='item', on_delete=models.CASCADE)

    def __str__(self):
        return self.name