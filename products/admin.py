from django.contrib import admin
from .models import Product, Category, Rating

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'created_at', 'updated_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name', 'description')

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',  'created_at', 'updated_at')
    search_fields = ('name', )
    list_filter = ('created_at',)

class RatingAdmin(admin.ModelAdmin):
    list_display = ('product', 'user', 'rate', 'comment', 'created_at', 'updated_at')
    list_filter = ('product', 'user', 'created_at')
    search_fields = ('product__name', 'user__username', 'comment')

admin.site.register(Product, ProductAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Rating, RatingAdmin)


