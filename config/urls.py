from django.contrib import admin
from django.urls import path, include
from store import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('signup/', views.signup, name='signup'),
    path('', views.home, name='home'),
    path('cart/', views.cart, name='cart'),
    path('cart/add/<int:pk>/', views.add, name='add'),
    path('cart/remove/<int:pk>/', views.remove, name='remove'),
    path('checkout/', views.checkout, name='checkout'),
]
