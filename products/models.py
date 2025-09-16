import uuid

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Avg,Q

# Create your models here.


class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    category = models.ForeignKey('Category', on_delete=models.CASCADE,related_name='products')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='products/images/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        db_table = 'products'
        
    def number_of_rating(self):
        rating_no = Rating.objects.filter(product=self)
        return len(rating_no) 
    
    def avg_product(self):
        average = Rating.objects.filter(product=self).aggregate(Avg('rate'))['rate__avg']
        return average
           
        
class Category(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        db_table = 'categories'

class Rating(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey('Product', on_delete=models.CASCADE,related_name='ratings')
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    rate = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.user.username} - {self.product.name}'

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Rate'
        verbose_name_plural = 'Rates'
        db_table = 'ratings'
        unique_together = ('product', 'user')
        constraints = [models.UniqueConstraint(fields=['product', 'user'], name='unique_rating')]
        indexes = [models.Index(fields=['product', 'user'])]
        
        