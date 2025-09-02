from django.contrib import admin
from django.urls import path
from ShopSmart import views

urlpatterns = [
    path('',views.home),
    path('registerseller/',views.registerseller),
    path('sellerlogin/',views.login),
    path('data/',views.users),
    path('products/',views.add_product_for_seller,name="products"),
    path('add/',views.addproducts),
    path('seller_products/',views.seller_products),
    path('sellers/',views.users),
    path('product/<str:category>',views.product_view,name='products_by_category'),
    path('auth-receiver', views.auth_receiver, name='auth_receiver'),
     path('login/', views.sign_in, name='sign_in'),
]
