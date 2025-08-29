from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length= 28)

class Tag(models.Model):
    name = models.CharField(max_length=28)

class Product(models.Model):
    name = models.CharField(max_length=50)
    stock = models.IntegerField()
    price = models.DecimalField(decimal_places=2, max_digits=6)
    description = models.TextField()
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)
    category = models.ForeignKey(Category, null=True, on_delete=models.PROTECT)
    tags = models.ManyToManyField(Tag, blank=True)

  

    

  
