from django.db import models
from django.contrib.auth.models import User

class Appliance(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="appliances")
    name = models.CharField(max_length=100)
    wattage = models.FloatField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.user.username})"

class UsageData(models.Model):
    appliance = models.ForeignKey(Appliance, on_delete=models.CASCADE, related_name="usage")
    timestamp = models.DateTimeField(auto_now_add=True)
    power_consumed = models.FloatField(help_text="kWh")
    cost = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.appliance.name} - {self.power_consumed} kWh"
