from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import BooksViewSet

router = DefaultRouter()

router.register(
    'books',
    BooksViewSet
)

urlpatterns = [
    path('', include(router.urls))
]