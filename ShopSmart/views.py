from django.shortcuts import render , redirect ,get_object_or_404
from .forms import register_seller,addproduct,sellerlogin,common_fields
from django.contrib import messages
from .models import *
from django.contrib.auth.decorators import login_required


def home(request):
    product = Products.objects.all()
    return render (request,'index.html' , {'product' : product})


def registerseller(request):
    if request.method == 'POST':
        form = register_seller(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = register_seller()
    
    return render(request, 'register_seller.html', {'form': form})


def login(request):
    if request.method == 'POST':
        form = sellerlogin(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            try:
                user = SupplierUser.objects.get(email = email , password = password)
                request.session['user_id'] = user.id
                return redirect('/seller_products')
            except SupplierUser.DoesNotExist:
                messages.error(request, "Invalid email or password")
    else:
        form = sellerlogin()

    return render (request,'sellerlogin.html',{'form' : form})


def users(request):
    data = SupplierUser.objects.all()
    return render(request, 'sellers.html', {'data': data})

def products(request):
    data = Products.objects.all()
    return render (request , 'productlist.html' , {'data' : data})




def addproducts(request):
    if request.method == 'POST':
        form = addproduct(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect ('/')
    else:
        form = addproduct()
    return render(request , 'addproduct.html', {'form' : form})




def seller_products(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('/sellerlogin')

    try:
        supplier = SupplierUser.objects.get(id=user_id)
    except SupplierUser.DoesNotExist:
        messages.error(request, "Seller not found. Please login again.")
        return redirect('/sellerlogin')

    # fetch supplier data rows
    supplier_data = SupplierData.objects.filter(supplier_id=user_id)

    combined_data = []
    for sd in supplier_data:
        try:
            product = Products.objects.get(id=sd.product_id)
        except Products.DoesNotExist:
            continue

        combined_data.append({
            "product_id": product.id,
            "product_name": product.product_name,
            "company": product.company,
            "description": product.description,
            "category": product.category,
            "image": product.image.url if product.image else None,
            "supplier_id": sd.supplier_id,
            "price" : sd.price,
            "Qunatity" : sd.Quantity,
            "data": sd.data,
        })

    return render(request, "addproduct_seller.html", {"data": combined_data})

def add_product_for_seller(request):
    if request.method == "POST":
        supplier_id = request.session.get("user_id")
        if not supplier_id:
            return redirect("/sellerlogin")

        supplier = SupplierUser.objects.get(id=supplier_id)
        product_id = request.POST.get("product_id")
        product = Products.objects.get(id=product_id)

        # ✅ Validate common fields
        form = common_fields(request.POST)
        if form.is_valid():
            common = form.cleaned_data  # {'price': ..., 'Quantity': ...}

            # ✅ Extract dynamic fields
            data = {}
            for key, value in request.POST.items():
                if key not in ["csrfmiddlewaretoken", "product_id", "price", "Quantity"]:
                    data[key] = value

            # ✅ Create or update SupplierData
            SupplierData.objects.update_or_create(
                supplier=supplier,
                product=product,
                defaults={
                    "price": common["price"],
                    "Quantity": common["Quantity"],
                    "data": data,
                }
            )

            return redirect("/seller_products")

    # GET request → show products + form
    products = Products.objects.all()
    form = common_fields()
    return render(request, "productlist.html", {"products": products, "form": form})


def product_view(request, category):
    product_ids = Products.objects.filter(category=category).values_list('id', flat=True)
    products = SupplierData.objects.filter(product_id__in=product_ids)
    product_list = []
    for p in products:
        product_list.append({
            "id": p.id,
            "supplier": p.supplier.name if p.supplier else None,
            "product_name": p.product.product_name if p.product else None,
            "data": p.data if p.data else {},
            "image": p.product.image.url if p.product and p.product.image else None, 
            "price" : p.price,
            "Desc" : p.product.description
        })

    return render(request,"customer/product.html",{"products": product_list})























import os
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from google.oauth2 import id_token
from google.auth.transport import requests

@csrf_exempt
def sign_in(request):
    
    return render(request, 'customer/login.html')


@csrf_exempt
def auth_receiver(request):
    token = request.POST['credential']
 
    try:
        user_data = id_token.verify_oauth2_token(
            token, requests.Request(), os.environ['GOOGLE_OAUTH_CLIENT_ID']
        )
    except ValueError:
        return HttpResponse(status=403)
 
    request.session['user_data'] = user_data
 
    return redirect('products')