from rest_framework import serializers
from .models import Appliance, UsageData

class ApplianceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appliance
        fields = '__all__'

class UsageDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsageData
        fields = '__all__'
