from django.urls import path

from  django.urls import include
from rest_framework.routers import DefaultRouter
from .views import ProductModelViewSet

router = DefaultRouter()
router.register('catalog', ProductModelViewSet)

urlpatterns = [
    path("",include(router.urls)),


]