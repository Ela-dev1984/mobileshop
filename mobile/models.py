from django.db import models

class MobileShop(models.Model):
    name_model=models.CharField(max_length=20)
    price=models.DecimalField(max_digits=7,decimal_places=2)
    sale=models.BooleanField(default=False)
    memory=models.DecimalField(max_digits=4,decimal_places=0)
    kamera=models.DecimalField(max_digits=4,decimal_places=1)

