from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('customers', views.CustomerViewSet)
router.register('menu-items', views.MenuItemViewSet)
router.register('orders', views.OrderViewSet)
router.register('order-items', views.OrderItemViewSet)

urlpatterns = [
    
    path('', views.menu_list, name='menu_list'),         
    path('orders-page/', views.order_list, name='order_list'),
    path('orders-page/new/', views.create_order, name='create_order'),

    
    path('api/', include(router.urls)),                   
]
