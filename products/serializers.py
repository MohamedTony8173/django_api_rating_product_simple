from rest_framework.serializers import ModelSerializer
from .models import Product, Category, Rating
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

class ProductSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = ('id', 'name', 'category', 'price', 'description', 'image','number_of_rating','avg_product')
        read_only_fields = ('created_at', 'updated_at')
        


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class RatingSerializer(ModelSerializer):
    class Meta:
        model = Rating
        fields = '__all__'
        read_only_fields = ( 'created_at', 'updated_at')
        
        
class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ('username','password')
        extra_kwargs = {'password':{'write_only':True,'required':True}}
        
