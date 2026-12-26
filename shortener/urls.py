from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()

router.register(
    r'api/shortener',
    views.ShortURLViewSet,
    basename='shorturl'
)

urlpatterns = [
    path('', include(router.urls)),
    path('<str:code>/', views.redirect_url, name='redirect_url'),
]