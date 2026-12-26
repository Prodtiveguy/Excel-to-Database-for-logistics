from django.core.management.base import BaseCommand
from openpyxl import load_workbook

from orders.models import Order

class Command(BaseCommand):
    help = "Import orders from an Excel file"

    def handle(self, *args, **options):
        workbook = load_workbook("sample_orders.xlsx")
        sheet = workbook.active

        for row in sheet.iter_rows(min_row= 2, values_only=True):
            order_number, customer, destination, delivery_date = row

            if delivery_date is not None:
                delivery_date = delivery_date.date()


            order, created = Order.objects.get_or_create(
                order_number = str(order_number),
                defaults={
                    "customer_name": customer,
                    "destination":  destination,
                    "delivery_date": delivery_date,
                },
            )
            if created: 
                self.stdout.write(f"Imported {order_number}")
            else:
                self.stdout.write(f"Skipped {order_number} (already exists.)")
        

                
