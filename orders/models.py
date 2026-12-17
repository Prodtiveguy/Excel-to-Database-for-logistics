from django.db import models

# Create your models here.


class Order(models.Model):
    order_number = models.CharField(max_length = 100, unique=True)
    customer_name = models.CharField(max_length = 20)
    destination = models.CharField(max_length = 25)
    delivery_date = models.DateField(null = True, blank= True)
    delivered = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.order_number} - {self.customer_name}" 
    