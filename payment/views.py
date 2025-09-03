from django.shortcuts import render
from rest_framework import viewsets
from .models import Product, Purchase
from .serializers import ProductSerializer, PurchaseSerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import AllowAny, IsAdminUser , IsAuthenticated
from django.shortcuts import get_object_or_404, render
from rest_framework.exceptions import ValidationError
from django.utils.crypto import get_random_string
import uuid
from .services.esewa_service import generate_signature
import json
from django.http import HttpResponseBadRequest
import base64
import requests


# Create your views here.

class ProductView(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    authentication_classes = [JWTAuthentication]
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        
        if self.action in ['create', 'update', 'partial_update', 'delete']:
            return [IsAdminUser()]
        return [IsAuthenticated()]
    

def checkoutView(request, pk):
    product = Product.objects.get(pk=pk)
    tax_amount = 0
    total_amount = product.price + tax_amount
    transaction_uuid = product.transaction_uuid
    secret_key = '8gBm/:&EnhH.1/q'
    product_code = 'EPAYTEST'
    data_to_sign = f"total_amount={total_amount},transaction_uuid={transaction_uuid},product_code={product_code}"

    signature = generate_signature(secret_key, data_to_sign)

    context={
        'product': product,
        'tax_amount': tax_amount,
        'total_amount': total_amount,
        'transaction_uuid': transaction_uuid,
        'product_code':product_code,
        'signature':signature
    }

    return render(request, 'checkout.html', context)
    













    

# def checkoutView(request, product_id):
#     product = Product.objects.get(pk = product_id)
#     transaction_uuid = uuid.uuid4()
#     tax_amount = 10
#     total_amount = product.price + tax_amount
#     secret_key = '8gBm/:&EnhH.1/q'
#     product_code = 'EPAYTEST'
#     data_to_sign = f"total_amount={total_amount},transaction_uuid={transaction_uuid},product_code={product_code}"
#     result = generate_signature(secret_key, data_to_sign)

#     context = {
#         'product': product,
#         'tax_amount': tax_amount,
#         'total_amount': total_amount,
#         'transaction_uuid': transaction_uuid,
#         'product_delivery_charge': 0,
#         'product_service_charge': 0,
#         'product_code': product_code,
#         'signature': result,
#     }

#     return render(request, 'checkout.html', context)
    

def success_view(request):
    context={}  # Create a dictionary to store the response
    data = request.GET.get('data')  # Get the data from the URL
    decoded_data = base64.b64decode(data).decode('utf-8')   # Decode the data
    data_dict = json.loads(decoded_data)    # Convert the data to a dictionary
    # Get the values from the dictionary
    total_amount = data_dict['total_amount'] 
    transaction_uuid = data_dict['transaction_uuid']
    product_code = data_dict['product_code']

    # Make a request to the eSewa API to get the transaction status
    request_url = f'https://uat.esewa.com.np/api/epay/transaction/status/?product_code={product_code}&total_amount={total_amount}&transaction_uuid={transaction_uuid}'
    response = requests.get(request_url)
    response = json.loads(response.text)

    # Put the Status in message key of the context dictionary
    context['message'] = response['status']
    print(context)
    return render(request, 'success.html',context)
 
# class PurchaseView(viewsets.ModelViewSet):
#     queryset = Purchase.objects.all()
#     serializer_class = PurchaseSerializer
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]
#     http_method_names = ['post']

#     def perform_create(self, serializer):

#         product_id = self.kwargs.get('product_pk')
#         product = get_object_or_404(Product, pk=product_id)

#         ## Dont allow the user to purchase the same product again or give them the warning if they do

#         if Purchase.objects.filter(user = self.request.user, product = product).exists():
#             raise ValidationError({'error': "You already purchased the product"})
        
#         purchase = serializer.save(user = self.request.user, product = product)
        





