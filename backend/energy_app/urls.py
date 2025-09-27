from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ApplianceViewSet, UsageDataViewSet

router = DefaultRouter()
router.register(r'appliances', ApplianceViewSet)
router.register(r'usage', UsageDataViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
