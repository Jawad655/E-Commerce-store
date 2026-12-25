from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

def pk():
    return models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Product', fields=[
            ('id', pk()),
            ('name', models.CharField(max_length=100)),
            ('description', models.TextField(blank=True)),
            ('price', models.DecimalField(decimal_places=2, max_digits=10)),
            ('image_url', models.URLField(blank=True))]),
        migrations.CreateModel(name='Order', fields=[
            ('id', pk()),
            ('address', models.TextField()),
            ('phone', models.CharField(max_length=20)),
            ('total', models.DecimalField(decimal_places=2, max_digits=12)),
            ('created', models.DateTimeField(auto_now_add=True)),
            ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))]),
        migrations.CreateModel(name='OrderItem', fields=[
            ('id', pk()),
            ('quantity', models.PositiveIntegerField()),
            ('price', models.DecimalField(decimal_places=2, max_digits=10)),
            ('order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='store.order')),
            ('product', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='store.product'))]),
    ]
