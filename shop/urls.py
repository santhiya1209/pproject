from django.urls import path
from . import views
from django.urls import path
from .views import legal_page_detail_view

app_name = 'shop'

urlpatterns = [
    path('', views.home, name='home'),                 
    path('about/', views.about_view, name='about'),    
    path('signup/', views.signup_view, name='signup'), 
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('products/', views.product_list, name='product_list'),
    path('category/<slug:slug>/', views.category_products, name='category_products'),

    # Cart URLs
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('checkout/', views.checkout, name='checkout'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('order-success/<int:order_id>/', views.order_success, name='order_success'),
   

    # Product detail last
    path('<slug:slug>/', views.product_detail, name='product_detail'),
    path('legal/<slug:slug>/', legal_page_detail_view, name='legal_page_detail')
]
