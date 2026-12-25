import os
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from store.models import Product
class Command(BaseCommand):
    def handle(self, *args, **kw):
        if not Product.objects.exists():
            for n, p in [('Wireless Mouse',1200),('Keyboard',2500),('Headphones',3500),('USB Drive 64GB',1500),('Laptop Bag',2800),('Smart Watch',6500)]:
                Product.objects.create(name=n, price=p, description=f'Sample {n.lower()} for the demo store.')
        u, pw = os.environ.get('ADMIN_USER'), os.environ.get('ADMIN_PASSWORD')
        if u and pw and not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, '', pw)
