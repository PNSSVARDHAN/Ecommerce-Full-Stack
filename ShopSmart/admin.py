from django.contrib import admin
from ShopSmart.models import *

# Register your models here.
class supplieruserAdmin(admin.ModelAdmin):
    list_display = ['name','shop_name','contact','address','email','password']
admin.site.register(SupplierUser,supplieruserAdmin)