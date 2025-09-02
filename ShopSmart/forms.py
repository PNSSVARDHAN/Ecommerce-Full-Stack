from django import forms 
from .models import *

class register_seller(forms.ModelForm):
     class Meta:
        model = SupplierUser
        fields = ['name', 'shop_name', 'contact', 'address', 'email', 'password']

class sellerlogin(forms.Form):
    email = forms.EmailField()
    password = forms.CharField()
    
class addproduct(forms.ModelForm):
    class Meta:
        model = Products
        fields = ['product_name','company','description','image','category']

class common_fields(forms.ModelForm):
    class Meta:
        model = SupplierData 
        fields = ['price','Quantity']