"""
Custom management command: loads sample categories and products
so you have something to look at immediately.

Run it with:  python manage.py load_sample_data
"""
from django.core.management.base import BaseCommand
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Loads sample categories and products into the database'

    def handle(self, *args, **options):
        electronics, _ = Category.objects.get_or_create(name='Electronics')
        fashion, _ = Category.objects.get_or_create(name='Fashion')
        home, _ = Category.objects.get_or_create(name='Home & Kitchen')

        sample_products = [
            {
                'name': 'Wireless Headphones',
                'description': 'Over-ear wireless headphones with noise cancellation and 30-hour battery life.',
                'price': 59.99,
                'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600',
                'category': electronics,
                'is_featured': True,
            },
            {
                'name': 'Smart Watch',
                'description': 'Fitness tracking smart watch with heart-rate monitor and notifications.',
                'price': 89.99,
                'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600',
                'category': electronics,
                'is_featured': True,
            },
            {
                'name': 'Classic Sneakers',
                'description': 'Comfortable everyday sneakers made from breathable canvas.',
                'price': 39.99,
                'image_url': 'https://images.unsplash.com/photo-1549298916-b41d501d3772?w=600',
                'category': fashion,
                'is_featured': True,
            },
            {
                'name': 'Leather Backpack',
                'description': 'Stylish vintage leather backpack, perfect for daily commute or travel.',
                'price': 74.50,
                'image_url': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600',
                'category': fashion,
            },
            {
                'name': 'Ceramic Coffee Mug Set',
                'description': 'Set of 4 handmade ceramic mugs, microwave and dishwasher safe.',
                'price': 24.99,
                'image_url': 'https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=600',
                'category': home,
                'is_featured': True,
            },
            {
                'name': 'Aroma Diffuser',
                'description': 'Ultrasonic essential oil diffuser with 7-color LED light.',
                'price': 29.99,
                'image_url': 'https://images.unsplash.com/photo-1602928321679-911be1e2b6a9?w=600',
                'category': home,
            },
        ]

        for data in sample_products:
            Product.objects.get_or_create(name=data['name'], defaults=data)

        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
