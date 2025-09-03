from rest_framework import serializers
from .models import User, Product, Purchase

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'password']

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class PurchaseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Purchase
        fields = ["id", "transaction_uuid", "status", "created_at"]
        read_only_fields = ["id", "transaction_uuid", "status", "created_at"]