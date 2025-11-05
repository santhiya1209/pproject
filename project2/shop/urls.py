from django.urls import path
from . import views
 
app_name = 'shop'
 
urlpatterns = [
    
    path('products/', views.product_list, name='product_list'),
    path('category/<slug:slug>/', views.category_products, name='category_products'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),

    
    # cart urls first
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
 
  
 
    # product detail last, because catch-all
    path('t-shirt/<slug:slug>/', views.product_detail, name='product_detail'),
 
    # homepage
    path('', views.product_list, name='product_list'),
]


 