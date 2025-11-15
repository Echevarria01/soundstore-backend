from django.db import models

class Instrument(models.Model):
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=200)
    instrument_type = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.brand} {self.name}"


class Stock(models.Model):
    instrument = models.OneToOneField(Instrument, on_delete=models.CASCADE, related_name="stock")
    quantity = models.IntegerField(default=0)

    def __str__(self):
        return f"Stock: {self.instrument} ({self.quantity})"
