from django.db import models
from djongo import models   

# Supplier models 

class SupplierUser(models.Model):   
    name = models.CharField(max_length=128)
    shop_name = models.CharField(max_length=128)
    contact = models.CharField(max_length=128)
    address = models.TextField()
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=120)

    def __str__(self):
        return self.shop_name


class Products(models.Model):
    product_name = models.CharField(max_length=128)
    company = models.CharField(max_length=128)
    description = models.TextField(max_length=1000)
    category = models.CharField(max_length=128)
    image = models.ImageField(upload_to='products/', blank=True, null=True)

    def __str__(self):
        return self.product_name



class SupplierData(models.Model):
    supplier = models.ForeignKey(SupplierUser, on_delete=models.CASCADE, related_name="data")
    product = models.ForeignKey(Products,on_delete=models.CASCADE,related_name="product_data")
    price = models.IntegerField(default=0)
    Quantity = models.IntegerField(default=0)
    data = models.JSONField(default=dict)

    class Meta:
        unique_together = ('supplier', 'product')

    def __str__(self):
        supplier_name = self.supplier.shop_name if self.supplier else "Unknown Supplier"
        product_name = self.product.product_name if self.product else "No Product"
        return f"{supplier_name} - {product_name}"
    

# USER MODELS

class User(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.email
    
class User_products(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)  
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product') 

    def __str__(self):
        return f"{self.user.username} - {self.product.product_name} ({self.quantity})"

