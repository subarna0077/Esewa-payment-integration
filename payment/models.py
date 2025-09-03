from django.db import models
import uuid
from django.contrib.auth import get_user_model

# Create your models here.

User = get_user_model()

class Product(models.Model):
    name = models.CharField(max_length=80)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_bestselling = models.BooleanField(default = True)

    def __str__(self):
        return f"{self.name} -{ self.price}"
    transaction_uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    
class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='products')
    status = models.CharField(
        max_length=20,
        choices=[("PENDING", "Pending"), ("SUCCESS", "Success"), ("FAILED", "Failed")],
        default="PENDING",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    ## esewa needs the transaction uuid , amount and signature 
    transaction_uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    ## we can get the price of a product from the Product model itself
