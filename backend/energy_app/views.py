from rest_framework import viewsets
from .models import Appliance, UsageData
from .serializers import ApplianceSerializer, UsageDataSerializer

class ApplianceViewSet(viewsets.ModelViewSet):
    queryset = Appliance.objects.all()
    serializer_class = ApplianceSerializer

class UsageDataViewSet(viewsets.ModelViewSet):
    queryset = UsageData.objects.all()
    serializer_class = UsageDataSerializer
