from django.contrib import admin
from django.urls import path
from webgiay_app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('dangky/', views.dangky, name='dangky'),
    path('logout/', views.logout_view, name='logout'),
    path('products/', views.product_list, name='product-list'),
    path('product/<int:product_id>/', views.product_detail, name='product-detail'),
    path('men/', views.men, name='men'),
    path('women/', views.women, name='women'),
    path('loai/<int:loai_id>/', views.sanphamtheoloai, name='sanphamtheoloai'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('order-complete/', views.order_complete, name='order-complete'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart_detail, name='add-to-cart-detail'),
path('danhmuc/<int:id>/', views.loaitheodanhmuc, name='loaitheodanhmuc'),
path('danhmuc/<int:id>/', views.sanpham_theo_danhmuc, name='sanpham_theo_danhmuc'),

    path('admin/', admin.site.urls),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

